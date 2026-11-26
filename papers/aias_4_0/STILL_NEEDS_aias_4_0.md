# AIAS 4.0 release: what it still needs, dated

Written Thu 2026-11-26 (US Central) on branch `aias-4.0-draft` (from `aias-3.0-prereg` @ `1072cdc`; pre-build, nothing public). Part in line: **Grounding** (v1.22); if its gate rule GB (v1.22 r2 §3.5) is not PASS, **Sentiment's redesign** (v1.21) takes its place if its own gate passes (Pablo, Thu 11/26, 6:54 am). Target: ship **Wed 2026-12-30** instead of Fri 2027-02-19, which needs GB = PASS, AIAS 3.0's data lock Sat 12/12 and the Preview's outputs Fri 12/11. Dates are fixed by a locked or dated record (cited) or by Pablo's dated messages, or derived with the step lengths of AIAS 3.0's schedule (`1072cdc`); a date that depends on an outcome says so.

## What exists today (copied into the drafts as {{L:KEY}} tokens, 113 keys, each with file + commit)

- AIAS 3.0's sources, unchanged (77 keys, `papers/aias_3_0/sources_aias3.py`).
- Grounding Paper A (v1.13): verdicts re-issued at Stage C2 `07d0e6c` (gate MARGINAL; H1 0.307 / 0.395, n 42; H2 −0.087 / 0.049; H3 UNDETERMINED, 23 / 27 / 24 units per run pair; H6 Coverage −0.304, n 33, MARGINAL; 42 of 112 rated); paper `32b85a5`.
- Grounding Paper B (v1.22): pre-registration **DRAFT r2** `d17dc92` (locks today as r3, tag `v1.22-prereg-r1`); two keys read from it are flagged as draft sources and a final build refuses them until re-pointed.
- Sentiment: v1.20 verdicts `d8efc4e` (separability from Presence FALSIFIED: 0.477 / 0.448 / 0.501); v1.21 locked `2b39fc5` (Tue 2026-11-24).
- AIAS 6.0 Preview pre-registration `598990b` (Grounding read by v1.13's gate; MARGINAL parts printed as descriptive rows, no I-test).
- AIAS 3.0 release pre-registration **r0 DRAFT** `1072cdc` (two keys, flagged as draft sources).

## What it still needs

| # | Item | Pre-registered? | Data it needs, and when it exists | Earliest | Depends on | Needs Pablo | Lands by 12/30? |
|---|---|---|---|---|---|---|---|
| 1 | **v1.22 lock** (r3, tag `v1.22-prereg-r1`); re-point `gb.*` keys and the pre-registration's v1.22 citations to the tag | v1.22 itself | none | Thu 11/26 (~10 am, per the instruction) | — | no (his lock) | yes |
| 2 | **t5 collected and scored** (v0.45) | yes (`v0.45-prereg-r1`) | t5 window from Thu 2026-12-03 06:00 UTC (`f827d9d`; v1.22 r2 header), 72 h | ~Dec 5–6 | — | no | yes |
| 3 | **v1.22 re-audit** of brand sites | yes (v1.22 C11) | right after t5's last call, est. Dec 3–5 (Pablo, 7:11 am) | Dec 3–5 | 2 | no | yes (sensitivity only) |
| 4 | **GB issued** (v1.22 Stage 1) | yes (v1.22 §3.5) | t5 scored (2) | **~Sun 12/6** (Pablo's estimate) | 1, 2 | only if MARGINAL (v1.13 §3) | **decides the path** |
| 5 | **Release pre-registration r1** (GB values; draft keys re-pointed; U4 counted read-only; synthetic precision note j = 3) → Pablo | **r0 drafted** (`osf/aias_4_0/prereg/PRE_REGISTRATION_aias_4_0.md`) | 4 | same day as 4 (~12/6) | 4 | **yes** (24-hour review; §17 choices) | yes |
| 6 | **Lock** `aias-4-0-prereg-r1` + v0.43 Grounding amendment (Appendix A), OSF ec6wh | — | 5 + 24 h | ~Mon 12/7 | 5 | no (automatic after 24 h) unless he holds | yes |
| 7 | **Scorer** `osf/aias_4_0/scripts/score_aias_4_0.py` + tests on synthetic data only (calibration, H4_G_Joint, pairwise rows, sensitivities, S-Q, class) | written to r0/r1 | none (synthetic) | can start now; ~2 sessions | — | no | yes, if written before 12/6 |
| 8 | AIAS 6.0 Preview outputs (Grounding's descriptive rows) | yes (locked) | t5 for v1.14 Stage 2 | **Fri 12/11** (public Tue 12/15) | — | no | yes (else addendum) |
| 9 | **AIAS 3.0 data lock** (class, score set, Cov\* rule) | 3.0 r0 (locks ~Sat 11/28) | 3.0 runs | **Sat 12/12** (3.0 r0 §11.4) | 3.0 lock | only if 3.0 is class C | yes |
| 10 | AIAS 4.0 runs (once each) → **data lock** `aias-4-0-data-locked`, class computed mechanically | in 5 | 6, 7, 8, 9; v0.45 and v1.22 t5 values for the selection | ~Sun 12/13 | 6–9 | class C pauses for his decision | yes |
| 11 | v1.22 Paper B **paper** published (Paper A → Paper B → release order) | n/a | 4 | `[OPEN]` (~12/16–12/23 if written alongside 3.0) | 4 | yes (whether 4.0 waits for it; pre-reg §17 choice 8) | **at risk** |
| 12 | Charts, paper (`build_aias4.py --mode final --part grounding`), report (fork of 3.0's report builder), page-by-page pre-flight | n/a | 10 | Wed 12/23 – Sat 12/26 (after 3.0 ships Tue 12/22) | 10, 3.0 ship | cover image, report code | yes, tight |
| 13 | Fable review of the full draft (milestone rule) | n/a | 12 | Sat 12/26 – Tue 12/29 | 12 | no | yes, tight (holiday week) |
| 14 | **Ship**: OSF `ec6wh/aias_4_0/`, website (`content/pending/aias-4-0.json` wired in, keep-up lines, Claims Register rows), GitHub | n/a | 13 | **Wed 12/30** | 13 | no | target |
| 15 | Predictive result for Grounding (v0.43 Stage 2) | amendment in 6 | outcome pulls from Wed 2027-03-10, three ≥ 24 h apart (`8c96d9c`) | not before Fri 2027-03-12 | 6 | no | **no, by design** (→ AIAS 5.0) |
| 16 | Keepa sales-rank month | no | licensed Keepa data, March 2027; never browse Amazon | March 2027 | his go | **yes** (spend, account) | **no, by design** |
| 17 | Grounding over months (t6 legs HB45, v1.22 Stage 2) | yes (v1.22 C12) | t6 (target 2027-02-12, `f827d9d`) | after mid-Feb 2027 | t6 | no | **no, by design** |

## If GB is not PASS (~Sun 12/6): the switch, and what falls to Fri 2027-02-19

- **GB FAIL, MARGINAL or UNDETERMINED → Grounding leaves AIAS 4.0 for now.** 4.0 keeps the **Fri 2/19** slot for the next part that passes (pre-registration §1.4).
- **Sentiment (v1.21) takes the place only if its GATE = PASS** (judge run from Mon 2026-12-07 06:00 UTC, `2b39fc5` §13; Stage J then Stage C; gate date `[OPEN]`) **and** v1.21 §8's pre-check (TONE against P, C\*, Cov\* on the same units; FALSIFIED turns PASS into FAIL) does not fail. Then: pre-registration r1 in the Sentiment form (Appendix B substitutions) reaches Pablo the day of that PASS; lock 24 h later; runs after 3.0's data lock; build with `--part sentiment` (the pre-build carries both wordings; tests cover both); ship Fri 2/19. A lock in 2026 deposits to ec6wh; anything deposited from January goes to OSF Registries (pre-registration) and Zenodo (data, paper, report), and ec6wh is read-only from 2027-02-19 (CLAUDE.md, Nov 25) — needs his Zenodo token and the December test deposit.
- **Neither passes** → no part is eligible now: Grounding UNDETERMINED can be decided by t6 only through a dated amendment before t6's answers exist (v1.22 r2 §3.5), which is unlikely to make 2/19; Grounding MARGINAL goes to Pablo (v1.13 §3); Sentiment has no further redesign (v1.21 §8). Claude writes a one-page options memo.
- **Both pass** → Grounding (issued first, ~12/6) is 4.0; Sentiment is the 5.0 candidate.

## Decisions for Pablo (nothing below is done)

- The pre-registration's §17 choices 1–8 (defaults stated there), in particular **choice 3** (G\* of t4, the score set's week, vs v1.22's pooled G\*: more units, partly seen) and **choice 8** (whether v1.22's Paper B paper must publish before 4.0).
- Report code, cover image, working titles (paper "Presence, Consistency, Coverage and Grounding"; report "Named, and Resting on Whose Pages").
- Keepa: go / no-go for the March 2027 month (not needed for 4.0).

## Threats to Wed 12/30

1. **GB not PASS** (v1.22's own prediction: HB1 MARGINAL "the most likely single outcome"; HB2 needs ≥ 30 units rated at both waves). Then 2/19.
2. **U4 below the floor** (bound 33 from v1.13's H6 set; three categories hold exactly 5): H4_G_Joint UNDETERMINED → class U (ships, weaker claim). The known MARGINAL Coverage pair (−0.304) makes class B likely even if the joint test is CONFIRMED.
3. **GB later than ~12/6** (t5 scoring, re-audit), or a hold of r1 past ~12/10, pushes the data lock past 3.0's ship window.
4. **AIAS 3.0 slipping** (its data lock 12/12, ship 12/22) or class C pauses 4.0 too.
5. **Holiday-week capacity**: 3.0 ship (12/22), 4.0 paper and report (12/23–12/26), Fable review (12/26–12/29) back to back; Mac and review time shared with the v1.21 judge run and v0.40 / Preview publication (12/14, 12/15).
6. **v1.22 Paper B paper** not published by 12/30 if Pablo wants it first (choice 8).
7. A slip past Thu 12/31 moves the deposit to Zenodo (needs his token and the December test deposit).

## Placeholders

`python3 papers/aias_4_0/tokens_aias4.py` prints the table (41 keys, 10 future inputs); `--inputs` prints the inputs with their dates; `PARTS` holds the 23 part-wording keys for each part. A final build (`build_aias4.py --mode final --part …`) refuses a missing value, a values file for the other part, a key still read from a draft commit, an `[OPEN]` marker and any token left; `tests/test_tokens_aias4.py` checks all of these for both parts.
