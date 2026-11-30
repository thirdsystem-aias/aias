# v0.45 (t5): which verdicts are possible, so day-of copy can be written now

Source of every rule: the locked pre-registration (`osf/v45/prereg/PRE_REGISTRATION_v0_45.md` §2, tag
`v0.45-prereg-r1`) and the locked scorer (`osf/v45/scripts/score_v0_45.py`, its `verdict_*` functions). Nothing here
changes a rule; it lists the outcomes and the copy each one needs. "Rehearsed" names the SYNTHETIC case (RUNBOOK_t5.md
section 2) that produced the class end to end; "tests" means it is reached only by the fill tests' mutated verdicts.

## 1. Per test

| Test | Possible labels | How each arises (scorer) | Rehearsed |
|---|---|---|---|
| `H_Stab_Presence` (PRIMARY) | CONFIRMED · PARTIAL · FALSIFIED · UNDETERMINED | CONFIRMED rho ≥ 0.70 and p < .05; FALSIFIED rho < 0.50; PARTIAL otherwise (incl. rho ≥ 0.70 with p ≥ .05); UNDETERMINED < 2 models kept at both waves in S0, or rho/p undefined. Reduced panel (2 models) is still labelled, with "reduced panel" | all four (A, B, F, H; reduced panel C) |
| `H_Stab_Consistency` | CONFIRMED · PARTIAL · FALSIFIED · UNDETERMINED (floor) · UNDETERMINED (panel) | CONFIRMED rho ≥ 0.50 and p < .05; FALSIFIED rho < 0.30; UNDETERMINED if n < 40 brands with phi defined at both waves, or any of the three models dropped in S0 at either wave | CONFIRMED A, PARTIAL G, FALSIFIED B, panel C; floor: tests |
| `H_Stab_Drift` | CONFIRMED · PARTIAL · FALSIFIED · UNDETERMINED (noise) · UNDETERMINED (panel) · UNDETERMINED (pair) | CONFIRMED p_exact ≥ .05 and SR ≥ 0.90; FALSIFIED p_exact < .05 and SR < 0.75; UNDETERMINED if mean within-wave rho < 0.30, a run pair has no rho, or < 2 models | CONFIRMED A, PARTIAL G, FALSIFIED B/F, noise E, panel H; pair: tests |
| `H_Stab_Search_Presence` | as the primary, on S1 | a budget stop that leaves S1 runs unsent drops S1 below 90% → UNDETERMINED (prereg §5.4: unsent calls count as unanswered) | CONFIRMED A, PARTIAL B, FALSIFIED F, UNDETERMINED D |
| Ranking (carried) | CONFIRMED · PARTIAL · FALSIFIED · UNDETERMINED · PENDING | v1.14 Stage 2's `H3_Retest_Reliability` as supplied; PENDING when no file is passed at the single scoring run | carried synthetic values; PENDING: tests |
| Grounding / Coverage / Sentiment legs | CONFIRMED · PARTIAL · FALSIFIED · UNDETERMINED · DESCRIPTIVE · NOT MEASURED | verdict only if the component's gate is PASS or MARGINAL (rho ≥ 0.50 and p < .05 / rho < 0.30 / n < 30); DESCRIPTIVE if the gate is anything else; NOT MEASURED without scores at both waves. Coverage and Sentiment: NOT MEASURED by design (§2.6) | A (active), B (descriptive), others not measured |
| S-Q sensitivity | same labels / coding-sensitive | a test whose S-Q label differs is reported as "coding-sensitive" in Results and the abstract (DEVIATIONS Entry 2); S-Q never replaces a verdict | same: all cases; coding-sensitive: tests |
| J1 | PASS (done, Nov 21) | Sonnet 5.5 codes t5 v0.23 recognition and its t4 codes stand for t4 | fixed |

Descriptive outputs with values a reader may misread (no verdict): the disattenuated rho\* can exceed 1 when rel3 is
low (case E 1.062); the cited-domain Jaccard is 0 when a model has no search-on answer at one wave; MC_Served flags a
"change" when a model answered nothing at t5 (the fill says "answered no t5 call" instead).

## 2. Headline classes (paper Discussion, brief title and plain summary)

The fill, the brief and the site hand-off pick one class from the primary test and the drift test:

| Class | Rule | Plain meaning for the day-of copy | Rehearsed |
|---|---|---|---|
| HOLD | Presence CONFIRMED and Drift CONFIRMED | the brand order held and moved no more than run-to-run noise | A, C, D |
| HOLD_MOVED | Presence CONFIRMED and Drift PARTIAL or FALSIFIED | the order held above the bar, with more movement than run-to-run noise | G |
| (text: HOLD_MOVED_OPEN) | HOLD_MOVED with Drift PARTIAL and p_exact ≥ .05 (the paper's PARTIAL_OPEN); a text variant of HOLD_MOVED in the brief and the site's found line (`wire_site_t5.py` `text_class`) | the order held; movement beyond run-to-run noise is not ruled out | G_open (case G with p_exact set to 0.30, `mutate_case.py`) |
| HOLD_NODRIFT | Presence CONFIRMED and Drift UNDETERMINED (runs too noisy, a pair incomputable, or < 2 models) | the order held; whether it moved more than noise couldn't be told | built from case A with the drift label overwritten (`mutate_case.py`, labels only, numbers inconsistent by construction) |
| PARTIAL | Presence PARTIAL | the order held in part, short of the bar | B, E |
| BROKE | Presence FALSIFIED | the order changed under the same model names | F |
| UNDET | Presence UNDETERMINED | the retest couldn't be settled (models lost) | H |

HOLD_NODRIFT was added during this rehearsal: the first rule put "Presence CONFIRMED, drift UNDETERMINED" into
HOLD_MOVED, whose sentence ("the exact drift test still found more movement") would have been wrong. In HOLD_NODRIFT
the brief still prints the cross-week ratio as its second number; consider another number for that class.

Second axis in the copy: Consistency (CONFIRMED / PARTIAL / FALSIFIED / UNDETERMINED) adds one sentence in the
Discussion and one finding in the brief. Search-on adds one sentence; UNDETERMINED there (budget stop) has its own line.

## 3. Copy to write before Thursday (one per class unless noted)

1. Paper Discussion: present for every class; read for tone (HOLD_MOVED wording above).
2. Brief: title, standfirst, the first finding and "What it means for brands" exist per class; UNDET needs a text-only
   layout (no numbers, no chart) or no brief.
3. Plain summary `found` (≤ 160 characters) and `short` (2 to 4 sentences): drafts per class in `wire_site_t5.py`.
4. Keeps-up lines (Home "how often the answers change", Methodology "What comes next", the stability lines that cite
   t4's run-to-run reliability): one variant per class.
5. Ranking pending / Grounding not measured: one sentence each if the paper ships before v1.14 Stage 2 and v1.22.
6. A reduced panel (a model lost on Dec 2 or during the window): one sentence naming the model and the replacement rule
   outcome (§4.3), for the paper, the brief note and the plain summary.
