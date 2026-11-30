# AIAS 4.0 release: what it still needs, dated

Written Thu 2026-11-26 (US Central) on branch `aias-4.0-draft` (from `aias-3.0-prereg` @ `1072cdc`; pre-build, nothing public); updated the same day with pre-registration r0b (7:13 am lock path; 7:39 am dates). Part in line: **Grounding** (v1.22). The release pre-registration **locks before t5's first call (Thu 2026-12-03 06:00 UTC) and is conditional on v1.22's GB = PASS** (r2 §3.5): with any other GB it never runs, so every t5-based 4.0 analysis is blind (Pablo, Thu 11/26, 7:13 am, via the control chat). The data locks are chained: the Preview's the day v1.14 Stage 2 exists, AIAS 3.0's right after it, AIAS 4.0's right after 3.0's and GB (same source). Pablo, Thu 11/26, 7:39 am (control chat): "Ok to (b)": the Preview public as soon as it is ready, about Thu 12/10; AIAS 3.0 about Tue 12/15; AIAS 4.0 about Fri 12/18 (if GB = PASS), each right after the previous one's data lock; and (a) v0.40's launch moved to Mon 11/30. Target: ship **about Fri 2026-12-18** (fallback Wed 12/30 if the chain slips; the Fri 2027-02-19 slot if GB is not PASS). Dates are fixed by a locked or dated record (cited) or by Pablo's dated messages, or derived; a date that depends on an outcome says so.

## What exists today (copied into the drafts as {{L:KEY}} tokens, 113 keys, each with file + commit)

- AIAS 3.0's sources, unchanged (77 keys, `papers/aias_3_0/sources_aias3.py`).
- Grounding Paper A (v1.13): verdicts re-issued at Stage C2 `07d0e6c` (gate MARGINAL; H1 0.307 / 0.395, n 42; H2 −0.087 / 0.049; H3 UNDETERMINED, 23 / 27 / 24 units per run pair; H6 Coverage −0.304, n 33, MARGINAL; 42 of 112 rated); paper `32b85a5`.
- Grounding Paper B (v1.22): pre-registration **DRAFT r2** `d17dc92` (locks today as r3, tag `v1.22-prereg-r1`; the tag did not exist at 07:42 CT); two keys read from it are flagged as draft sources and a final build refuses them until re-pointed.
- Sentiment: v1.20 verdicts `d8efc4e` (separability from Presence FALSIFIED: 0.477 / 0.448 / 0.501); v1.21 locked `2b39fc5` (Tue 2026-11-24). Context only: the 4.0 pre-registration registers no Sentiment analysis (r0's Appendix B moved to `SENTIMENT_SWITCH_NOTES.md`).
- AIAS 6.0 Preview pre-registration `598990b` (Grounding read by v1.13's gate; MARGINAL parts printed as descriptive rows, no I-test).
- AIAS 3.0 release pre-registration **r0 DRAFT** `1072cdc` (two keys, flagged as draft sources).
- **U4 counted (r0b, read-only, no statistic): 32 units in 5 categories** (v0.19 9, v0.20 5, v0.21 8, v0.22 5, v0.23 5), from rated flags at `949be61` (`v112_unit_table.csv`) and `07d0e6c` (`v1_13_verdicts.json`, `brand_domains_v1_13.csv`); pre-registration §5.1.

## What it still needs

| # | Item | Pre-registered? | Data it needs, and when it exists | Earliest | Depends on | Needs Pablo | Lands by 12/18? |
|---|---|---|---|---|---|---|---|
| 1 | **v1.22 lock** (r3, tag `v1.22-prereg-r1`); re-point `gb.*` keys and the pre-registration's v1.22 citations to the tag (at r1, if the tag exists) | v1.22 itself | none | Thu 11/26 (~10 am, per the instruction) | — | no (his lock) | yes |
| 2 | **AIAS 3.0 pre-registration lock** (`aias-3-0-prereg-r1`); re-point `r3.*` keys at r1 if the tag exists | 3.0 r0 | none | ~Sat 11/28 (estimate) | — | yes (3.0's 24 h) | yes |
| 3 | **Release pre-registration r1** (tags re-pointed if they exist; synthetic precision note, j = 3, U4's shape) → Pablo | **r0b drafted** (`osf/aias_4_0/prereg/PRE_REGISTRATION_aias_4_0.md`) | none | **by Mon 11/30 (morning)** | — | **yes** (24-hour review; §17 choices) | yes |
| 4 | **Lock** `aias-4-0-prereg-r1` + v0.43 Grounding amendment (Appendix A, conditional on GB = PASS), OSF ec6wh | — | 3 + 24 h | **Tue 12/1; latest safe Wed 12/2 evening CT** (before Thu 12/3 06:00 UTC) | 3 | no (automatic after 24 h) unless he holds | yes |
| 5 | **Scorer** `osf/aias_4_0/scripts/score_aias_4_0.py` + tests on synthetic data only (calibration, H4_G_Joint, pairwise rows, sensitivities, S-Q, class, MQ_Gate refusal) | written to r0b/r1 | none (synthetic) | in progress on branch `aias-4.0-scorer` (another lane); before GB | — | no | yes, if ready before ~12/6 |
| 6 | **t5 collected and scored** (v0.45) | yes (`v0.45-prereg-r1`) | t5 window from Thu 2026-12-03 06:00 UTC (`f827d9d`; v1.22 r2 header), 72 h | ~Dec 5–6 | 4 must precede its first call | no | yes |
| 7 | **v1.22 re-audit** of brand sites | yes (v1.22 C11) | right after t5's last call, est. Dec 3–5 (Pablo, 7:11 am) | Dec 3–5 | 6 | no | yes (sensitivity only) |
| 8 | AIAS 6.0 Preview **data lock** (Grounding's descriptive rows) | yes (locked) | the day v1.14 Stage 2 exists | **~Fri 12/4 – Sat 12/5** (control chat, 7:13 am; was Fri 12/11); public ~Thu 12/10 (7:39 am; was Tue 12/15) | 6 | no | yes (else addendum) |
| 9 | **AIAS 3.0 data lock** (class, score set, Cov\* rule) | 3.0 r0 | 3.0 runs | **right after 8** (control chat, 7:13 am; 3.0 r0 §11.4 at `1072cdc` still says Sat 12/12) | 2, 8 | only if 3.0 is class C | yes |
| 10 | **GB issued** (v1.22 Stage 1) | yes (v1.22 §3.5) | t5 scored (6) | **~Sun 12/6** (Pablo's estimate) | 1, 6 | only if MARGINAL (v1.13 §3) | **decides whether 4.0 runs** |
| 11 | AIAS 4.0 runs (once each) → **data lock** `aias-4-0-data-locked`, class computed mechanically | in 3 | 4, 5, 8, 9, 10 = PASS; v0.45 and v1.22 t5 values for the selection | **~Sun 12/6 – Mon 12/7** (right after 9 and 10; control chat) | 4, 5, 8–10 | class C pauses for his decision | yes |
| 12 | v1.22 Paper B **paper** published (Paper A → Paper B → release order) | n/a | 10 | `[OPEN]` | 10 | yes (whether 4.0 waits for it; pre-reg §17 choice 8) | **at risk** |
| 13 | Charts, paper (`build_aias4.py --mode final --part grounding`), report (fork of 3.0's report builder), page-by-page pre-flight | n/a | 11 | Tue 12/8 – Sun 12/13 (estimate; alongside 3.0's paper, which ships ~Tue 12/15) | 11 | cover image, report code | yes, tight |
| 14 | Fable review of the full draft (milestone rule) | n/a | 13 | Mon 12/14 – Thu 12/17 (estimate) | 13 | no | yes, tight |
| 15 | **Ship**: OSF `ec6wh/aias_4_0/`, website (`content/pending/aias-4-0.json` wired in, keep-up lines, Claims Register rows), GitHub | n/a | 14 | **~Fri 12/18** (control chat, 7:39 am; fallback Wed 12/30 if the chain slips) | 14 | no | target |
| 16 | Predictive result for Grounding (v0.43 Stage 2) | amendment in 4 (void unless GB = PASS) | outcome pulls from Wed 2027-03-10, three ≥ 24 h apart (`8c96d9c`) | not before Fri 2027-03-12 | 4, 10 | no | **no, by design** (→ AIAS 5.0) |
| 17 | Keepa sales-rank month | no | licensed Keepa data, March 2027; never browse Amazon | March 2027 | his go | **yes** (spend, account) | **no, by design** |
| 18 | Grounding over months (t6 legs HB45, v1.22 Stage 2) | yes (v1.22 C12) | t6 (target 2027-02-12, `f827d9d`) | after mid-Feb 2027 | t6 | no | **no, by design** |

**Alternative adopted** (Pablo, Thu 11/26, 7:39 am, control chat: "Ok to (b)"): the Preview public about Thu 12/10, AIAS 3.0 about Tue 12/15, AIAS 4.0 about Fri 12/18. v0.40's launch is Mon 11/30 (item (a); was Mon 12/14).

**Inconsistency to resolve (not edited here):** AIAS 3.0 r0 (`1072cdc`) still states its data lock as Sat 2026-12-12 and its ship as Tue 2026-12-22; the control chat of 7:13 am chains 3.0's data lock right after the Preview's and (7:39 am) aims 3.0 at about Tue 12/15. AIAS 4.0's text cites 3.0's data lock as "right after the Preview's data lock (control chat, 7:13 am)".

## If GB is not PASS (~Sun 12/6): nothing of the 4.0 pre-registration runs

- **GB FAIL, MARGINAL or UNDETERMINED → the locked AIAS 4.0 (Grounding) pre-registration is never run.** MQ_Gate refuses; a dated not-run note goes into `osf/aias_4_0/anchor/DEVIATIONS.md` and a void note beside Appendix A in `v43/prereg/`, within one day of GB. AIAS 4.0 keeps the **Fri 2/19** slot for the next part that passes **under its own release pre-registration** (pre-registration §1.4).
- **Sentiment (v1.21) is the candidate in line** (judge run from Mon 2026-12-07 06:00 UTC, `2b39fc5` §13; Stage J then Stage C; gate date `[OPEN]`). If its GATE = PASS, a separate AIAS 4.0 (Sentiment) release pre-registration is written (working notes: `papers/aias_4_0/SENTIMENT_SWITCH_NOTES.md`, r0's Appendix B verbatim), carries v1.21 §8's pre-check first (TONE against P, C\*, Cov\* on the same units; FALSIFIED turns PASS into FAIL), goes to Pablo, locks 24 h later; build with `--part sentiment` (the pre-build carries both wordings; tests cover both); ship Fri 2/19. A lock in 2026 deposits to ec6wh; anything deposited from January goes to OSF Registries (pre-registration) and Zenodo (data, paper, report), and ec6wh is read-only from 2027-02-19 (CLAUDE.md, Nov 25) — needs his Zenodo token and the December test deposit.
- **Neither passes** → no part is eligible now: Grounding UNDETERMINED can be decided by t6 only through a dated amendment before t6's answers exist (v1.22 r2 §3.5), which is unlikely to make 2/19; Grounding MARGINAL goes to Pablo (v1.13 §3); Sentiment has no further redesign (v1.21 §8). Claude writes a one-page options memo.
- **Both pass** → Grounding (issued first, ~12/6) is 4.0; Sentiment is the 5.0 candidate.

## Decisions for Pablo (nothing below is done)

- The pre-registration's §17 choices 1–8 (defaults stated there), in particular **choice 1** (lock before t5; what happens if a hold runs past Wed 12/2 evening), **choice 3** (G\* of t4, the score set's week, vs v1.22's pooled G\*: more units, partly seen) and **choice 8** (whether v1.22's Paper B paper must publish before 4.0).
- Report code, cover image, working titles (paper "Presence, Consistency, Coverage and Grounding"; report "Named, and Resting on Whose Pages").
- Keepa: go / no-go for the March 2027 month (not needed for 4.0).

## Threats to about Fri 12/18

1. **GB not PASS** (v1.22's own prediction: HB1 MARGINAL "the most likely single outcome"; HB2 needs ≥ 30 units rated at both waves). Then nothing runs and the slot is 2/19.
2. **The lock slipping past Thu 12/3 06:00 UTC** (a hold of r1 past Wed 12/2 evening CT): the t5-based inputs are no longer blind (MQ_PreT5; §17 choice 1).
3. **U4 at the floor's edge:** counted 32 units, three categories at exactly 5; if AIAS 3.0's data lock rates one unit fewer in v0.20, v0.22 or v0.23, that category drops and U4 can fall below 30 → H4_G_Joint UNDETERMINED → class U (ships, weaker claim). The known MARGINAL Coverage pair (−0.304) makes class B likely even if the joint test is CONFIRMED.
4. **GB later than ~12/6** (t5 scoring, re-audit), or the Preview / 3.0 data locks later than ~12/5, pushes the 4.0 data lock and compresses the paper window.
5. **AIAS 3.0 slipping** (data lock, ship ~12/15) or class C pauses 4.0 too.
6. **Capacity**: 3.0 and 4.0 papers drafted in parallel (12/8–12/13, estimate), Fable review 12/14–12/17 (estimate) in the same days as 3.0's ship (~12/15), Preview public ~12/10, the v1.21 judge run from 12/7, and the v0.40 launch (Mon 11/30) running beside the lock week; Mac and review time shared.
7. **v1.22 Paper B paper** not published by 12/18 if Pablo wants it first (choice 8).
8. A slip past Thu 12/31 moves the deposit to Zenodo (needs his token and the December test deposit).

## Placeholders

`python3 papers/aias_4_0/tokens_aias4.py` prints the table (41 keys, 10 future inputs); `--inputs` prints the inputs with their dates; `PARTS` holds the 24 part-wording keys for each part. A final build (`build_aias4.py --mode final --part …`) refuses a missing value, a values file for the other part, a key still read from a draft commit, an `[OPEN]` marker and any token left; `tests/test_tokens_aias4.py` checks all of these for both parts.
