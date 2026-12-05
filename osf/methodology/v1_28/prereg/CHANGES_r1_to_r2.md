# v1.28 pre-registration: changes from DRAFT r1 to DRAFT r2

Lane C8 of the control chat: Thu 2026-12-03, about 4:35 to 5:01 pm CT (paused), resumed Sat 2026-12-05 from about 8:37 am CT. Source of the items: review R34 (`_runner_tmp/r1203_ctl_R34/review-v1-28-prereg-r1-dec03.md`, about 4:17 to 4:31 pm CT on Dec 3): of review R12's 25 items 23 fixed and 2 partly fixed (S6, S9); new findings 1 blocking, 8 should-fix, 11 nits; "nothing found here changes the design". r1 (`PRE_REGISTRATION_v1_28_DRAFT_r1.md`, SHA-256 `a8c3ea279e97b9de6100cb5c65bd4c6e7d53576748a84f1510721f85b5174024`) and r0 are unchanged. Every item was accepted. The design is unchanged: no hypothesis, band, floor, seed, verdict matrix or panel changes. r2 is **not lockable** yet (its first section and §13 say why).

Every rule and every line of code in r2 was written on Thu Dec 3. On Sat Dec 5, after the coordinator reported that v1.26 had been collected and scored once that morning (8:17 am CT, commit `400495f` on branch `coverage-wording-prereg`), this lane changed only wording, the record of what has been seen (§7 and §11), this file, DEVIATIONS Entry 0's wording and the change log, and committed. It didn't open v1.26's outputs.

## Blocking

**NB1 (the R12 check couldn't run as registered).** Done; all four gaps closed in `check_situations_v1_28.py` and §4.2 R12.
1. *Definitions.* The prompt now carries Paper A's one-line definitions of the seven cue types (`cep_sets_v1_12.md` §1), and R12 quotes them and the seven rule texts exactly as sent. The template with the definitions and rules filled in is frozen by SHA-256 (`fecff302…1e49`, constant `TEMPLATE_SHA256`, checked before any call); every sent prompt's SHA-256 goes into the record.
2. *Pass rule across rounds, and an agreement measure that can fail.* An industry passes iff all 14 of its situations pass in one and the same valid call, and the latest valid call for an industry counts. Round k+1 re-checks only the industries that haven't passed; the script refuses a round whose industries' situations are unchanged (no re-asking without a redraft; an industry whose calls were all CHECK_FAIL may be asked again), never repeats a round and stops after three. The agreement figures are round 1's (% and Cohen's κ over the 112; no valid label counts as a disagreement), and the gate is κ on round 1 ≥ 0.80, which redrafting can't cure. The r2 dry run shows the gate failing: 24 wrong round-1 labels give κ 0.75 and the check fails although every industry passes in round 2.
3. *Labels.* Lower-cased, "_" and "-" read as spaces, surrounding spaces, quotes and end punctuation removed, inner spaces collapsed; anything else is no label ("feeling" stays no label). Rule flags count only when their first token is R3 to R9.
4. *Real call path.* `--run --round N --go "<Pablo's ok>"`: refuses without `--go`, builds the OpenAI client only after every refusal check, sends only `model`, `input` and `max_output_tokens` (16,384), no system prompt, no tools; a reply from another served model is CHECK_FAIL. The $2.00 cap is held in code: before each call the worst case (prompt characters as input tokens, 16,384 output tokens, about $0.17) is reserved, and a call isn't sent if recorded spend plus worst case would pass $2.00; recorded spend comes from returned usage, reasoning tokens included; a reply without usable usage, an API error included, is charged its worst case. The record `prereg/situation_check_v1_28.json` is written after every call. Tested only on a mocked client with every socket blocked (13 cases, listed in R12 and in `dryrun/dry_run_check_situations_v1_28.json`).
The $2.00 also counts in the collection guard (NS8). The paid check hasn't run: it waits for Pablo's explicit ok (D13).

## Should-fix

| Item | What r2 did |
|---|---|
| NS1 checker's vendor is a panel vendor | R12, §12 item 4 and the script's header now say the checker is from the same provider as one panel arm (GPT-6 Astra) and reads the drafter's situations and no panel answer; D13's alternative names the only option that removes the point (a vendor outside the panel). |
| NS2 kit doesn't implement section 9 | `apply_cap_cell` caps the robust cell in code (every cell from a CONFIRMED, CONFIRMED_REVERSED or FALSIFIED primary becomes MARGINAL; UNDETERMINED with fewer than two models). §9 and §4.1 state the two-model P rule (C_P/2 on the remaining models, π̂ on their answers; `p_exact(..., n_models)`, default unchanged) and §6.1 and §9 say MC_IL_Reliability runs on the remaining models. The dry run sends a two-model and a one-model panel through `verdicts` on synthetic worlds: before the cap 4 CONFIRMED, 5 FALSIFIED, 1 MARGINAL; after it 10 MARGINAL; robust cells all MARGINAL; with one model every test UNDETERMINED. |
| NS3 nothing shows what C1 did | New sensitivity S-IL-float (`il_float`: v1.19's `ku / nu - kc / nc` on the same counts, category set as a parameter; checked bit for bit against v1.19's `il_from_t4` in the dry run), beside every test; §0's row now reads "§6.2's formula and eligibility (computed exactly, C1)"; §12 item 11 records that C1 came after v1.19's result. |
| NS4 Cov\* reproducibility | Cov\* stays unrounded. SCORED_ONCE gets numpy's build configuration (`env_record`: `numpy.show_config(mode="dicts")`, BLAS and LAPACK; here "accelerate"); MC_CovTies reports exactly equal within-category pairs and pairs closer than 10⁻⁹; S-Cov-ties ranks such chains as tied; the reproduction tolerance is fixed now in §8 (v1.19 Entry 3's option (i): labels exact, numbers |diff| < 0.01 strict; `reproduces`, `REPRO_TOL = 0.01`), with dry-run cases (0.005 passes, 0.02 and a changed label or missing key fail). |
| NS5 case-sensitive common words; alias audit not carried | MC_Alias carried over (v0.44's audit rows for the new answers plus, per case-sensitive unit, matches and prose-initial matches, `alias_audit_summary`). S-Alias: without the common-word units (fixed now: INS02, INS06, INS08, INS13, INS15, GRO11, QSR07, QSR09, APR06, FAS16) more than 25% [proposed] of whose matches are prose-initial. On R34's test sentences the dry run flags INS02, INS06 and INS13. The hotel sub-brand point is a fifth risk in §3 and in §12 item 2 (pinned coder: the sub-brand list codes 0 units). |
| NS6 three COI overstatements | (a) The supply sentence now says the ties were met while searching for agency work and that no search for supply ties was run, so the list isn't exhaustive (§10, Entry 0, `coi_screen_v1_28.txt`). (b) IHG and Kroger read "listed as current on a third-party client list read on December 3, 2026"; Entry 0 records that the same list still shows Popeyes as current. (c) D9 and §6.2 now list HOT05 with GRO01 and PHA06. An S-COI test below the floor is pre-worded "S-COI not computable below the floor" (§5 label d, Entry 0). The Declarations still match v1.26 §10 apart from the listed changes (checked again with R34's sentence comparison: 12 of v1.26's 15 sentences word for word, the rest exactly the study-specific changes of the source note) and give no Harman acquisition date. |
| NS7 S-Q one-sided, unpinned | §6.2: both sides (Paper A's S-Q Coverage tables and t4's S-Q coded tables). §8 pins the wrapper (`quotes_v1_12.py` at `ea38d62`, `c60b41ec…a645`, the version that ran S-Q at `779da4c`; v1.19 Entry 2 names the earlier `3ee968e`, `8e8ee5c3…1551`), Paper A's S-Q tables at `779da4c` and t4's at `47f1748`, each with SHA-256. |
| NS8 the $2 not in the guard | `acquire_v1_28.py`: `starting_spend()` = the check's recorded spend (all rounds) + on a resume the `usd_billed` of every record already in `data/v128_raw.jsonl`; `--collect` refuses without the check's record or if it doesn't say the check passed. Dry run: from a check at its $2.00 cap the worst-case guard pauses after 130 calls ($80.34) and stops after 162 ($99.56); with a $3.00 resume on top, 125 ($80.55) and 157 ($99.60). |

## Partly fixed items of review R12

| Item | State at r2 |
|---|---|
| S6 COI screen's two open parts | Closed what needs no search: one basis for the years, the overstatements (NS6), and exact worklists in Entry 0 (OPEN 1: the 147 units not yet in the agency table, one query each; OPEN 2: the 24 FAS and 16 APR units, one Korean query each; none of the 40 is in Samsung C&T's recorded portfolio). The Declarations now name both open parts as limits. **Left open:** both need web searches, which this lane didn't run; a runner lane closes them, or Pablo accepts them as stated limits. |
| S9 check defined but not run | The check is now runnable as registered and tested (NB1). **Left open:** the paid run itself (cap $2.00), which needs Pablo's explicit ok (D13), then any redrafts and re-checks. |

## Nits

| Item | What r2 did |
|---|---|
| N1 two-model FALSIFIED wording | Fixed sentence in §5 (label a) and §9 rule 4: "On a two-model panel the estimate fell in the null band; reported as MARGINAL (two-model panel)."; the scorer returns it as a note. |
| N2 reuse of Paper A's situations | R10 states it, with the three near phrases quoted. |
| N3 items on a cue-type border | IN-WHEN-B redrafted ("My current policy ends next week and I need new coverage quickly."; the old sentence was the same situation as IN-WHOM-B). PH-WHERE-B and HO-WHAT-B kept; the check, now with definitions, decides them. |
| N4 screens | HO-WHY-A redrafted ("I travel for work every week and want a predictable, hassle-free stay."); "rewards" added to the R6 screen and to R6's text for the checker. FA-WHY-A kept knowingly (durability; no heritage word). New probe file SHA-256 `30f22b03…8d3b`; MC_BrandFree and the lexical screens 0 hits; 8 to 15 words. |
| N5 Paper A's automotive sentence | D4 quotes it. |
| N6 dates | One basis (dated report, otherwise the client list, named); Nationwide "2009 to about 2016", Pizza Hut "appointed in 2018 and listed to 2024", in §10, Entry 0 and `coi_screen_v1_28.py`. |
| N7 hashes; cost labels | §8 gives the SHA-256 of Paper A's six and t4's five files (from v1.19's run log); `cost_v1_28.py` labels updated (`draft`, price note), every number unchanged. |
| N8 stage script | `b1_stage_v1_28.sh` takes the scratch folder as an argument, refuses a non-empty one, deletes nothing and finds the repository from its own location; re-run with it: the B1 check's output is byte-identical to r1's. |
| N9 en dash, prime, backtick, acute accent | MC_OddChar flag (`odd_char_flag`); the dry run flags the answer holding "Chick–fil–A" and "McDonald′s" (two units' codes would change). |
| N10 small mismatches | "identity load reliability not computable" defined in §6.1; t₆'s window stated as coded (Feb 12 00:00 up to Feb 16 00:00 UTC) in §4.5 and the code; the checker's rule texts now equal R12's (R8 and R9 split the same way in §4.2). |
| N11 CLAUDE.md copy's Harman date | Not a v1.28 item; r2 states no Harman acquisition date (source note in §10). |

## Re-runs (offline, empty environment, `nice -n 10`, one at a time)

All eight offline scripts exit 0; re-run again on Sat Dec 5, every output was byte-identical to the r2 outputs of Thu Dec 3. Against r1 (HEAD `8045d20`):
- **Byte-identical:** `eligibility_projection_v1_28.json`, `phase_b_reask_cost_v1_28.json`, `model_verification_v1_28.json`, and `b1_tie_check_v1_28.json` (re-staged with the new stage script, re-run, `cmp` equal).
- **Intended differences:** `probes_v1_28.jsonl`, `.md`, `mc_prelock_v1_28.json` (two redrafted situations, the probe SHA-256, the "r2" label; MC_BrandFree and the lexical screens still 0 hits); `coi_screen_v1_28.txt` (the notes' wording, the supply-list limit, the label; still 0 string matches and "all real"); `cost_v1_28.json` (`draft` and `prices_note` only; $24.27 / $33.53 for 1,080 calls unchanged); `dry_run_acquire_v1_28.json` (label, probe SHA-256, the new `guard_start_r2` block; 1,080 specs and the 133/165 worst case unchanged); `dry_run_check_situations_v1_28.json` (the prompt now carries definitions, the mocked paid-path tests, the cost estimate with reasoning tokens; r1's five fake-reply scenarios unchanged); `dry_run_score_v1_28.json` (label and new tests only; every r1 test value unchanged).

## Cost

Collection unchanged: $24.27 central, $33.53 high for 1,080 calls; hard cap $100 with the pause at $80. The check: cap $2.00 in code (estimate about $0.22 per round with an assumed 2,000 reasoning tokens per call, up from r1's $0.05 without them), counted inside the $100. **Planned maximum unchanged: $35.53.**

## Where this lane did not follow a suggestion to the letter

- NB1: the gate is κ on round 1 ≥ 0.80 (the review offered that or dropping the gate); a round-1 κ below it can't be cured by redrafting.
- NS5: "sentence-initial common words" is made mechanical as a fixed common-word list plus "prose-initial" matches (a sentence start in running prose, followed by a lower-case word); genuine prose mentions also count, so S-Alias errs toward removing units. The 25% share is [proposed].
- N3 and N4: two situations were redrafted before the check rather than left for it.

No review item was rejected.
