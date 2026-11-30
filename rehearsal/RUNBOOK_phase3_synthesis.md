# Phase 3 construct-validity final synthesis: rehearsal scaffolding and what is missing

Mon 2026-11-30, AIAS 5.0 lane of the AIAS runner, SYNTHETIC only. Nothing collected, called, paid, tagged or deposited.

**What it is.** Roadmap SSOT, PHASE S (post-6.0): predictive validity with the full composite, discriminant validity against Mental and Physical Availability, and the "Phase 3 Construct Validity final synthesis paper". Control panel milestone row 20 (as read into STILL_NEEDS_aias_5_0.md on 11/26): start Mon 3/29, ~Fri 2027-04-02; STILL_NEEDS row 28 and D6 ask whether it moves up with 5.0. The roadmap also records that v0.29 was the Phase 3 *baseline* synthesis (SSRN 6870778) and that "the final post-6.0 synthesis stays in PHASE S".

**Nothing for it exists yet.** No branch, tag, file or commit names it (searched Mon 11/30: git log --all, branch and tag lists); the roadmap lists it as a title only.

## What the rehearsal did

`rehearsal/scripts/rehearse_phase3_synthesis.py OUT [--parts P,C,Cov,G,S] [--seed 7]`:

1. Ran v0.29's locked Campbell-Fiske scorer (`osf/v29/scripts/score_v29.py`, read with `git show v0.43:...`, unchanged) on SYNTHETIC verdict files in v0.25's and v0.26's schemas. It ran (exit 0, CONFIRMED on the synthetic numbers) and printed its two anchor warnings, as it should for numbers that aren't the published ones.
2. A STAND-IN generalisation to k parts x 3 outside measures (convergent: later search interest; discriminant: one Mental Availability and one Physical Availability measure), each part x discriminant cell scored by v0.29's own `score()` with its locked thresholds (C2 |ρ| < 0.20, α 0.05, C3 > 0). On seed 7: eight cells CONFIRMED, Sentiment x MA FALSIFIED (C3 -0.008), Sentiment x PA PARTIAL; the stand-in overall rule (any FALSIFIED) gave FALSIFIED. The overall rule is not anyone's decision; a pre-registration has to fix it.
3. Checked which inputs exist (path or tag only, no value read).

| Input | Where | Exists |
|---|---|---|
| v0.25 convergent (Google Trends) | `osf/v25/v25_verdicts.json`, only on branch v0.36 | yes |
| v0.26 discriminant (Amazon BSR) | `osf/v26/v26_verdicts.json` (v0.43) | yes |
| v0.27 convergent (HubSpot) | `osf/v27/v0.27_verdicts.json` (v0.43) | yes |
| v0.28 discriminant (BRAND database) | `osf/v28/v28_verdicts.json` (v0.43) | yes |
| v0.29 baseline | `osf/v29/data/v29_verdicts.json` (v0.43) | yes |
| #67 combined v0.27 + v0.28 paper | `origin/v0.27-28-combined` | drafted |
| v0.43 Stage 1 | `osf/v43/v43_stage1_verdicts.json` (v0.43) | yes |
| v0.43 Stage 2 | pulls from Wed 2027-03-10 | no |
| #62 monthly snapshots | not pre-registered | no |
| #63 discriminant vs Mental and Physical Availability | not pre-registered; measures [OPEN] (D3) | no |
| AIAS 5.0 release outputs | after the 5.0 data lock | no |

## What is missing (precisely)

1. **A pre-registration**: which legs it binds (v0.25 to v0.29, #67, v0.43 Stages 1 and 2, #62, #63, the 5.0 outputs), the matrix (parts x measures), the per-cell rule (v0.29's, or another), the overall rule and the headline wording for every outcome. Under the 2027 convention it goes to OSF Registries.
2. **#63's measures** (D3): which outside measures stand for Mental and Physical Availability, on which brands. The archived candidates (v0.26 Amazon sales rank, v0.28 BRAND norms) sit on earlier panels and categories than the five-category omnibus.
3. **#62's pre-registration** (snapshots), proposed ~Fri 12/18 in STILL_NEEDS.
4. **A scorer**, a paper template with tokens, report content, and builders. The AIAS 5.0 builders on this branch (data lock, charts, report, site) are the nearest pattern; v0.29's scorer is the nearest scoring pattern.
5. **The v0.25 verdict file lives only on branch v0.36**; a scorer that reads by `git show` must name that ref.
6. **The date** (D6): ~4/2 after 5.0 on ~3/19 to 3/26; Pablo's call whether it moves up.
