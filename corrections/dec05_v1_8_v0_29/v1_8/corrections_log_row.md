# v1.8: corrections-log row draft (Dec 5, 2026)

DRAFT. Format of `claude/corrections-log-r1-final.md` (internal master, one row per event) and of the public /corrections/ page (`boards/Corrections.dc.html`, entry c-N). Number: the next free public number on the day the note goes up (21 if nothing else goes up first; the public page ends at c-20 on website main 81ccc31). The employer isn't named (log rule).

## Internal master row

| # | Date and time (CT) | Study / paper | What was wrong | What changed | Numbers changed? | Where | Reason class | Source record |
|---|---|---|---|---|---|---|---|---|
| 21 (or next) | (upload day; OSF stamp) | v1.8 Consistency instrument (SSRN 6963359): H_PositionalDissociation | The scorer averaged J only over models that named the brand; the pre-registration and §2.3 average over all model pairs of the six-model panel. Under the locked J, ρ(J, μ) = +0.734 fires the locked small-set contingency, and ρ(φ, J_adj) = −0.744 is past the 0.70 ceiling. The Nov 30 note's "J is unaffected" (row 11) was checked on the scored J only | Dated note beside the paper on OSF restating the verdict; a note under the abstract on /studies/v1-8/ and beside the PositionalDissociation test in Methodology; row 11's site entry gets a pointer. The paper, its figures, the report and the SSRN copy stay as published | Yes, one verdict: H_PositionalDissociation CONFIRMED → FALSIFIED (redundant). Figures: ρ(J, μ) +0.194 as scored, +0.734 as defined; ρ(φ, J) −0.403 as scored (−0.397 with ties), ρ(φ, J_adj) −0.744 as defined. H_MeanIndependent and every other v1.8 verdict stand | OSF `methodology/v1_8/ERRATUM_<date>.md`; /studies/v1-8/, /methodology/, /corrections/ (c-11 pointer) | Rule applied wrongly | Lane A33 (Dec 3) and A36 (`_runner_tmp/r1203_ctl_A36/verify-v1-8-j-definition-dec03.md`, Dec 5); recompute `corrections/dec05_v1_8_v0_29/recompute_v1_8_j.py` on branch corrections-v1-8-v0-29-dec05; tags v1.8-prereg-r4 (16ae2ae), v1.8-results-r1 (85d2202) |

## Public page entry (c-N), the site's wording

- **Date:** (upload day)
- **Reason class:** Rule applied wrongly
- **Study / paper:** v1.8 Consistency instrument (SSRN 6963359): the positional test
- **What was wrong:** The pre-registration defines J, the positional measure, as an average over every pair of the six models. The scorer averaged only over pairs of models that both named the brand. Under the J the paper defines, J moves with how often a brand is named (0.734), so a check fixed in advance replaces it with a chance-corrected J, and that one moves with φ at −0.744, past the 0.70 line where the two count as redundant. Entry 11 said the check wouldn't have fired; that holds only for the J the scorer computed.
- **What changed:** Dated note beside the paper on OSF; a note under the abstract and one beside the PositionalDissociation test in Methodology. The paper, its figures, the report and the SSRN copy stay as published.
- **Numbers changed?** Yes, one verdict: the positional test (H_PositionalDissociation) reads FALSIFIED where the paper says CONFIRMED. The paper's ρ(φ, J) = −0.403 is the scored J; under the defined J the figure is −0.744. Mean-independence and every other v1.8 verdict stand.
- **Where:** OSF methodology/v1_8/ERRATUM_<date>.md; /studies/v1-8/, /methodology/

## Line added to entry c-11 (Numbers changed?)

After "The small-set check reads ρ(J, μ) = 0.19, so it wouldn't have fired.": add "That holds for J as the scorer computed it; under the J the paper defines, the check fires and the positional test reads FALSIFIED (entry N)."

## Class tally after merge

Rule applied wrongly +1 (primary).
