# v0.29: corrections-log row draft (Dec 5, 2026)

DRAFT. Same format as the v1.8 row. Number: the next free public number on the day the note goes up (after the v1.8 row if both go up the same day, in the order they go up). The SSRN declaration part is already private row E5 of `claude/corrections-log-addendum-dec03.md` and keeps its own row.

## Internal master row

| # | Date and time (CT) | Study / paper | What was wrong | What changed | Numbers changed? | Where | Reason class | Source record |
|---|---|---|---|---|---|---|---|---|
| (next) | (upload day; OSF stamp) | v0.29 Presence construct-validity baseline (SSRN 6870778) | The paper calls the convergent coefficient (0.7411) a C_P correlation; it correlates the Presence composite (C_P = 6 for all 24 v0.25 brands). It names Opus 4.5 and Sonnet 4.5 for the convergent data, which record Opus 4.7 and Sonnet 4.6. Figure 2 draws a "convergent floor (0.50)" the pre-registration doesn't set. The pre-registration lists v0.17, v0.19, v0.20 and v0.21 as excluded from the discriminant claim; the scorer used v0.26's pooled 88 brands (63 from v0.19 to v0.21), unrecorded | Dated note beside the paper on OSF; a note under the abstract on /studies/v0-29/. The revised PDF for SSRN (branch ssrn-rev-v0.29-dec03-r2, plus the exclusion sentence) carries the text; paper, figures and report stay as published | No published number or verdict. One labelled value added: with the exclusion list read literally (v0.16 only, ρ = +0.048, n = 25), C3 = 0.693 and H_CV_Baseline stays CONFIRMED | OSF `v29/CORRECTION_<date>.md`; /studies/v0-29/ | Description or citation error; rule applied wrongly (discriminant set; verdict unchanged) | A15 (`claude/audit-v0-25-v0-26-v0-29-reproduction-dec03.md`, items (b), N5, N6, N7); recompute `corrections/dec05_v1_8_v0_29/recompute_v0_29.py` on branch corrections-v1-8-v0-29-dec05; v0.29-prereg-r1 (a66c8d8); verdict files cc36d7a, f89bb13, 191a793; W2's r2 e94af1d |

## Public page entry (c-N), the site's wording

- **Date:** (upload day)
- **Reason class:** Description or citation error; rule applied wrongly
- **Study / paper:** v0.29 Presence construct-validity baseline (SSRN 6870778): how it describes its two legs
- **What was wrong:** The paper says the search-interest side tested the recognition score; it tested the full Presence measure, since every brand there had full recognition. It names two Claude models that the data for that side don't record (they record Opus 4.7 and Sonnet 4.6). A 0.50 line in Figure 2 looks like a threshold and isn't one. The pre-registration also set three of the sales-rank categories outside the claim, and the score used them, with no record of the choice.
- **What changed:** Dated note beside the paper on OSF and a note under the abstract. The revised PDF for SSRN carries the corrected text. The paper, its figures and the report stay as published.
- **Numbers changed?** No. With only the category the pre-registration left in, the gap is 0.693 (0.741 published), and the verdict stays CONFIRMED.
- **Where:** OSF v29/CORRECTION_<date>.md; /studies/v0-29/

## Study-page note (website `content/corrections.json`, new key "v0.29")

"Correction (<day> December 2026): the search-interest side of this test used the full Presence measure (0.74), and the sales-rank side its recognition part. The search-interest data were collected with Claude Opus 4.7 and Sonnet 4.6. The 0.50 line in Figure 2 is a visual guide. With only the sales-rank category the pre-registration left in, the gap is 0.69, and the verdict stays CONFIRMED. See the corrections log." (link /corrections/#c-N)
