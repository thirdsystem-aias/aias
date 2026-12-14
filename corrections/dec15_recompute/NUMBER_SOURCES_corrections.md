# Number sources for the corrections of December 15, 2026

Every number in the four posted texts, where it appears, and the file and row it comes from. `consistency_recompute/results/recompute.csv` is cited as RC (row id in the first column, `combined` and `ties_only` columns), `j_recompute/results/J_RECOMPUTE.csv` as JR, and `consistency_recompute/results/labels.csv` as LB. Values are rounded half-up to the precision shown in the text from the seven-decimal columns of RC (`combined_7dp`, `ties_only_7dp`, `reproduced_published_7dp`, `apostrophe_only_7dp`); the four-decimal columns are those values rounded once.

## 1. AIAS 2.0 addendum, section 2 table

| Row | Printed | Both changes | RC row (combined) |
|---|---|---|---|
| v1.7 pooled ρ(CV-CPC, Presence), n = 38 (Abstract; Table 2 and Figure 2, p. 8) | 0.766 | 0.765 | A01 (0.7651) |
| v1.8 \|ρ(CV-CPC, μ)\|, n = 55 (§4.1 and Figure 2, p. 8) | 0.682 | 0.685 | B01 (0.6846) |
| v1.8 pooled \|ρ(φ, μ)\| over 197 readings (Abstract; §4.1 and Figure 2, p. 8) | 0.091 | 0.105 | B02 (0.1050) |
| v1.8 \|ρ(φ, μ)\| over the 84 brands (§4.1, p. 8, printed twice) | 0.082 | 0.065 | B03 (-0.0653) |
| v1.8 ρ(φ, J), n = 74, J as the v1.8 scorer computed it (§4.1, p. 8; section 4 below) | −0.403 | −0.389 | B08 (-0.3894) |
| \|ρ(C\*, P)\| in May, n = 55 (Abstract; §4.2, p. 9) | 0.073 | 0.072 | C01 (0.0716) |
| Drift ρ, n = 80 (§4.2, p. 9; Table 3) | 0.032 | 0.018 | E15 (0.0176) |
| June coupling of the φ and recall ranks (§4.2, p. 9) | 0.151 | 0.158 | E17 (0.1583) |
| Identity load ρ, n = 53 (§4.2, p. 9) | −0.008 | −0.006 | D01 (-0.0060) |
| its p_perm (§4.2, p. 9) | 0.955 | 0.966 | D02 (0.9659) |
| Presence retest over five months, n = 112 (Abstract; §4.4, p. 10; Table 3) | 0.954 | 0.956 | C05 (0.9564) |
| C\* retest over three weeks, n = 53 (§4.4, p. 10) | 0.736 | 0.740 | C06 (0.7397) |
| C\* retest over five months, n = 52 (Abstract; §4.4, p. 10; Table 3) | 0.647 | 0.648 | C07 (0.6484) |
| Frame-structure null for C\*, mean (§4.4, p. 11) | 0.438 | 0.439 | C08 (0.4390) |
| Raw φ retest over three weeks, n = 83 (§4.4, p. 11) | 0.645 | 0.642 | B09 (0.6415) |
| Raw φ retest over five months, n = 80 (§4.4, p. 11) | 0.681 | 0.678 | E01 (0.6782) |
| Frame-structure null for raw φ, 95th percentile (§4.4, p. 11) | 0.509 | 0.510 | E03 (0.5098) |
| p_frame for raw φ (§4.4, p. 11) | 0.0001 | 0.0002 | E04 (0.0002) |
| Decay D for φ (§4.4, p. 11) | 0.019 | 0.020 | E09 (0.0200) |
| its 95% interval (§4.4, p. 11) | −0.132 to 0.168 | −0.136 to 0.175 | E10 and E11 (-0.1356 and 0.1755) |
| Decay D for recall (§4.4, p. 11) | 0.002 | 0.001 | E12 (0.0012) |
| upper end of its interval (§4.4, p. 11) | 0.032 | 0.030 | E14 (0.0300) |
| Floored composites, ρ(A, P), lowest of the range 0.971–0.997 (§4.5, p. 12) | 0.971 | 0.972 | C11 (0.9716) |
| Shrinkage, ρ(C, P) for φ in May (§4.5, p. 12) | 0.715 | 0.718 | C14 (0.7183) |

Rows whose "Erratum of November 30, one change" column carries a number come from the `ties_only` column (ties) or the November 30 erratum text (re-code values, item 3), all in RC for the same row id. The entries "0.082 (item 4)" and "none" quote that erratum and were not recomputed.

## 2. AIAS 2.0 addendum, other numbers

| Number(s) | Where | Source |
|---|---|---|
| 106 statistics | Source paragraph | RC row count |
| 0.03 to 0.02, 0.95 to 0.96, 0.09 to 0.11 (report, two-decimal labels) | Section 2 | RC E15 (0.0176295), C05 (0.9563999), B02 (0.1050023), `combined_7dp` |
| 0.95, 0.65, 0.58 to 0.96, 0.64, 0.59 (paper Figure 5) | Section 2 | RC C05 (0.9563999), B09 (0.6415013), C09 (0.5853125), `combined_7dp` |
| 0.6415013 and 0.1754924 | Section 2 | RC B09 and E11, `combined_7dp` |
| 238 entries compared, two differ | Section 3 | LB: 238 compared entries, differences in the v0.37 input hash and reconciliation note |
| 3 answers changed (1 May, 2 November, 0 June) | Section 1 | J recompute, `apos_probe.out.txt` |
| 0.306 (published 0.304), 0.30 bar | Section 3 | RC F04, combined column; 0.304 printed value |
| 0.868, 0.456, 0.530, 0.944, 0.946 | Section 4 | printed in the synthesis paper section 4.5; K1 and K2 values of the candidates under J as scored, in `j_recompute/results/v19_candidates.out.txt` |
| -0.403 | Section 4 | JR J01 published_float |
| 0.091, 0.105, -0.065 | Section 2 note | RC B02, B03 combined |
| -0.13 to -0.16, 72% to 67%, 14.24 to 14.36 | Section 6 | RC H01, H03, H04 |
| November 25, November 30, December 15, December 13 | Sections 5, 6 | dates of the coding notes and notes, from the corrections log |

## 3. v1.8 note

| Number(s) | Where | Source |
|---|---|---|
| +0.194 / -0.403 / 9 discordant, CONFIRMED | Section 1, as scored | JR J02, J01, J05, J07 (published_float) |
| +0.734, -0.744 | Section 1, under the definition | JR J02, J01 (registered_J_float_dec5) |
| +0.7343 / +0.7342, -0.7443 / -0.7441 | Section 1 | JR J02, J01 (registered_J_float_dec5, registered_J_exact_ties_dec5) |
| +0.736, -0.740 | Section 1 | JR J02, J01 (registered_J_combined) |
| -0.397, -0.389 | Section 1 | JR J01 (published_exact_ties, J_as_scored_combined) |
| 41 of 74, 74 brands, Sisley J = 1 and 1/9 | Section 1 | `j_recompute/results/v18_instrument_rebuild.csv` (J as scored against J as defined, per brand) |
| 0.723, 0.715 (lowest of the alternatives) | Section 1 | JR J08-PP, exact ties and combined columns |
| 0.50, 0.70, 112 units, 16 pages | Section 1 | pre-registration thresholds and the posted PDF |
| +0.19 | Section 2 and 1 | JR J02 published_float, rounded |
| -0.082, -0.065, 0.642 | Section 3 | RC B03, B09 |
| +0.107 (29 low-recall brands) | Section 3 | RC B04 |
| -0.040, -0.039, -0.054 pooled standardised | Section 3 | `j_recompute/results/v18_rebuild.out.txt`, field pooled_standardised in the apostrophe_recode__ties, published_coding__ties and published_coding__float lines |
| 0.091 to 0.105 | Section 3 | RC B02 |
| 0.685 (0.682) | Section 3 | RC B01 |
| 0.645 (0.642) | Section 3 | RC B09 |
| eight candidates, none passes | Section 4 | JR J10 to J46 (J46 selection: none) |
| 11 (log entry), November 10, 13 and 30, December 3 to 5, December 13 | various | corrections log and posted notes |

## 4. v1.8 README

The README carries the note's values of record: 0.065 (RC B03), 0.685 (RC B01), 0.642 (RC B09), −0.744 and the 0.70 ceiling (JR J01, registered_J_float_dec5), and −0.403 with 9 discordant units (JR J01, J05). The paper's values it mentions (0.091, 0.682, 0.645) are quoted from the paper. Counts of units (84 of 112, 29 low-recall, 28 true-zeros, 0 at the ceiling) are unchanged from the deposited README.

## 5. v1.9 note

-0.40 (the paper's quotation of -0.403, p. 4), eight candidates and the outcome "no composite" come from JR J01 and J46. Dates are those of the posted notes.

## 6. Flag columns of the recompute table

The four flag columns of `recompute.csv` come from the seven-decimal columns, compared at the printed precision of each row. Row A04 is printed in scientific notation (2.0e-8), so it is compared at one mantissa decimal: the four runs give 2.0e-8, 2.4e-8 (ties only), 1.8e-8 (apostrophe only) and 2.2e-8 (both), and all three move flags read yes. Totals over the 106 rows: 50 move at printed precision, 39 with ties alone, 35 with the apostrophe re-code alone. No posted text states these totals.
