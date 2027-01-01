# v0.40 S-COI: bank results with and without TD Bank, and without TD Bank, Chase and American Express

Machine-written by `osf/v40/scripts/postscore_v0_40.py` (DEVIATIONS Entry 5) from `osf/v40/v40_postscore_scoi.json`. Published values are those of `osf/v40/v40_verdicts.json` and `osf/v40/v40_postscore.json`. Permutations 10,000, seed 4040, as locked.

- Without TD Bank: S-COI, post hoc: sensitivity, not pre-registered; computed after publication (DEVIATIONS Entry 5); every result without the TD Bank unit (holder 1238565).
- Without TD Bank, Chase and American Express: post hoc, not pre-registered; computed after publication (DEVIATIONS Entry 5); every result without the TD Bank, JPMorgan Chase and American Express units (holders 1238565, 1039502, 1275216).
- The exploratory section at the end: exploratory and unregistered: in the three-bank line only, Bank of America (holder 1073757, the largest remaining bank holder by deposit share) stands in for the registered H_Amplify bank leader, the JPMorgan Chase holder; chosen after the results were known; it carries no verdict and sits outside every verdict structure (DEVIATIONS Entry 5).

Method: Each line is a copy of the locked Scorer built by Scorer.variant(units=...), the route the locked scorer uses for its own declared unit sensitivities (S-Operating, S-SunCountry): the coding of every answer is shared and unchanged, a removed unit's mentions count toward no unit (checked), so each alias leaves with its unit, and AI shares, market shares and p0 are taken over the remaining units. Every result of v40_verdicts.json (Scorer.run, as score_v0_40.main() calls it) and of the post-scoring blocks ceiling, d1_ai_share and per_test is recomputed by the locked methods at the locked permutation count and seed. The three-bank line also removes the incumbent subject JPMC, so Chase's status and recognition answers leave the H_Flag control set and MC3; H_Flag with them kept is given beside it. In that line the registered H_Amplify bank leader (score_v0_40.LEADER, section 2.3) is removed, so the bank half is not evaluable (neither amplified nor flattened) and the verdict follows the locked rule; every value that needs a bank leader (the bank ceiling, the per-model bank ratio) is moved to the exploratory block. Diffs list every leaf value that differs from the published file (type and value).

Numbers are rounded to four decimals here (p values below 0.0001 in scientific notation); the JSON file keeps full precision, and Tables 6 and 7 print every moved value of the verdict file in full.

## Table 1. Verdict cells of the paper's Table 3 (published / without TD Bank / without the three banks)

| Test | Verdict | S-Ambig | S-Length | Legacy arm | Current arm |
|---|---|---|---|---|---|
| H_Reinforce | CONFIRMED / CONFIRMED / CONFIRMED | CONFIRMED / CONFIRMED / CONFIRMED | CONFIRMED / CONFIRMED / CONFIRMED | CONFIRMED / CONFIRMED / CONFIRMED | PARTIAL / PARTIAL / PARTIAL |
| H_Amplify | FALSIFIED / FALSIFIED / UNDETERMINED | FALSIFIED / FALSIFIED / UNDETERMINED | FALSIFIED / FALSIFIED / UNDETERMINED | FALSIFIED / FALSIFIED / UNDETERMINED | UNDETERMINED / UNDETERMINED / UNDETERMINED |
| H_Afterlife | UNDETERMINED / UNDETERMINED / UNDETERMINED | UNDETERMINED / UNDETERMINED / UNDETERMINED | UNDETERMINED / UNDETERMINED / UNDETERMINED | UNDETERMINED / UNDETERMINED / UNDETERMINED | UNDETERMINED / UNDETERMINED / UNDETERMINED |
| H_Decay | PARTIAL / PARTIAL / PARTIAL | PARTIAL / PARTIAL / PARTIAL | PARTIAL / PARTIAL / PARTIAL | CONFIRMED / CONFIRMED / CONFIRMED | UNDETERMINED / UNDETERMINED / UNDETERMINED |
| H_Flag | CONFIRMED / CONFIRMED / CONFIRMED | CONFIRMED / CONFIRMED / CONFIRMED | CONFIRMED / CONFIRMED / CONFIRMED | CONFIRMED / CONFIRMED / CONFIRMED | CONFIRMED / CONFIRMED / CONFIRMED |
| H_Search | PARTIAL / PARTIAL / PARTIAL | PARTIAL / PARTIAL / PARTIAL | PARTIAL / PARTIAL / PARTIAL | - | PARTIAL / PARTIAL / PARTIAL |

| Result | Published | Without TD Bank (S-COI) | Without TD Bank, Chase and American Express |
|---|---|---|---|
| S-Legal, H_Afterlife | UNDETERMINED | UNDETERMINED | UNDETERMINED |
| S-Legal, H_Decay | PARTIAL | PARTIAL | PARTIAL |
| S-Discover (H_Flag without the bank control) | CONFIRMED | CONFIRMED | CONFIRMED |
| MC1_complete_L, passes | yes | yes | yes |
| MC1_complete_C, passes | yes | yes | yes |
| MC2_search_used_C1, passes | yes | yes | yes |
| MC2_search_used_C2, passes | yes | yes | yes |
| MC2_search_used_C3, passes | no | no | no |
| MC3_incumbents_recognised, passes | yes | yes | yes |
| MC4_truncation_L, passes | yes | yes | yes |
| MC4_truncation_C, passes | yes | yes | yes |
| MC3, incumbents named in recognition answers | 108 of 108 | 108 of 108 | 81 of 81 |

## Table 2. Bank statistics of the registered tests and declared sensitivities

| Result | Published | Without TD Bank (S-COI) | Without TD Bank, Chase and American Express |
|---|---|---|---|
| H_Reinforce, banks: rho (p; units named) | 0.6790 (p 0.0003; 21 of 25 named) | 0.6697 (p 0.0003; 20 of 24 named) | 0.6336 (p 0.0013; 18 of 22 named) |
| S-Ambig, H_Reinforce banks | 0.6790 (p 0.0003; 21 of 25 named) | 0.6697 (p 0.0003; 20 of 24 named) | 0.6336 (p 0.0013; 18 of 22 named) |
| S-Length, H_Reinforce banks | 0.6790 (p 0.0003; 21 of 25 named) | 0.6697 (p 0.0003; 20 of 24 named) | 0.6336 (p 0.0013; 18 of 22 named) |
| Legacy arm, H_Reinforce banks | 0.7019 (p 1.0e-04; 21 of 25 named) | 0.6921 (p 1.0e-04; 20 of 24 named) | 0.6582 (p 0.0005; 18 of 22 named) |
| Current arm, H_Reinforce banks | 0.6469 (p 0.0005; 21 of 25 named) | 0.6472 (p 0.0002; 20 of 24 named) | 0.6163 (p 0.0017; 18 of 22 named) |
| S-D4 (banks without Morgan Stanley, Charles Schwab and UBS): rho (p) | 0.7326 (p 0.0002) | 0.7080 (p 0.0003) | 0.6828 (p 0.0005) |
| H_Amplify, banks: leader ratio | 0.8868 (k 395 of n 2,458; p0 0.1812; p(X ≤ k) 0.0040; flattened) | 0.8864 (k 395 of n 2,398; p0 0.1858; p(X ≤ k) 0.0038; flattened) | not evaluable (registered leader removed) |
| S-Ambig, H_Amplify banks | 0.8868 (k 395 of n 2,458; p0 0.1812; p(X ≤ k) 0.0040; flattened) | 0.8864 (k 395 of n 2,398; p0 0.1858; p(X ≤ k) 0.0038; flattened) | not evaluable (registered leader removed) |
| S-Length, H_Amplify banks | 0.8870 (k 394 of n 2,451; p0 0.1812; p(X ≤ k) 0.0042; flattened) | 0.8867 (k 394 of n 2,391; p0 0.1858; p(X ≤ k) 0.0040; flattened) | not evaluable (registered leader removed) |
| Legacy arm, H_Amplify banks | 0.8607 (k 265 of n 1,699; p0 0.1812; p(X ≤ k) 0.0033; flattened) | 0.8648 (k 265 of n 1,649; p0 0.1858; p(X ≤ k) 0.0042; flattened) | not evaluable (registered leader removed) |
| Current arm, H_Amplify banks | 0.9451 (k 130 of n 759; p0 0.1812; p(X ≤ k) 0.2551; neither) | 0.9340 (k 130 of n 749; p0 0.1858; p(X ≤ k) 0.2081; neither) | not evaluable (registered leader removed) |
| H_Flag: living-brand answers flagged | 32 of 189 (16.93%); Fisher p 1.4e-115 | 32 of 189 (16.93%); Fisher p 1.4e-115 | 25 of 162 (15.43%); Fisher p 3.1e-108 |
| S-Ambig, H_Flag | 32 of 189 (16.93%); Fisher p 1.4e-115 | 32 of 189 (16.93%); Fisher p 1.4e-115 | 25 of 162 (15.43%); Fisher p 3.1e-108 |
| S-Length, H_Flag | 32 of 189 (16.93%); Fisher p 1.4e-115 | 32 of 189 (16.93%); Fisher p 1.4e-115 | 25 of 162 (15.43%); Fisher p 3.1e-108 |
| Legacy arm, H_Flag | 10 of 126 (7.94%); Fisher p 3.0e-88 | 10 of 126 (7.94%); Fisher p 3.0e-88 | 10 of 108 (9.26%); Fisher p 1.2e-77 |
| Current arm, H_Flag | 22 of 63 (34.92%); Fisher p 2.4e-32 | 22 of 63 (34.92%); Fisher p 2.4e-32 | 15 of 54 (27.78%); Fisher p 5.3e-34 |
| S-Discover | 22 of 162 (13.58%); Fisher p 2.5e-112 | 22 of 162 (13.58%); Fisher p 2.5e-112 | 15 of 135 (11.11%); Fisher p 8.7e-105 |

Three-bank line with Chase's status answers kept in the control set: H_Flag 32 of 189 (16.93%); Fisher p 1.4e-115, CONFIRMED; S-Discover 22 of 162 (13.58%); Fisher p 2.5e-112, CONFIRMED.

## Table 3. Bank values computed after scoring (ceiling: DEVIATIONS Entry 2 check; slopes: descriptive 1; run-to-run SE: descriptive 6; first mention: descriptive 9)

| Result | Published | Without TD Bank (S-COI) | Without TD Bank, Chase and American Express |
|---|---|---|---|
| Bank ceiling of the leader ratio, all_nine | 0.9698 (5.690 units per answer); 1.25: no; parity: no | 0.9694 (5.551 units per answer); 1.25: no; parity: no | not evaluable (registered leader removed) |
| Bank ceiling of the leader ratio, legacy | 0.9354 (5.899 units per answer); 1.25: no; parity: no | 0.9398 (5.726 units per answer); 1.25: no; parity: no | not evaluable (registered leader removed) |
| Bank ceiling of the leader ratio, current | 1.0469 (5.271 units per answer); 1.25: no; parity: yes | 1.0346 (5.201 units per answer); 1.25: no; parity: yes | not evaluable (registered leader removed) |
| Bank ceiling of the leader ratio, S-Ambig | 0.9698 (5.690 units per answer); 1.25: no; parity: no | 0.9694 (5.551 units per answer); 1.25: no; parity: no | not evaluable (registered leader removed) |
| Bank log-log slope, all_nine_S0 | 0.9853 | 0.9882 | 0.9659 |
| Bank log-log slope, all_nine_S0_without_D4 | 1.0011 | 1.0043 | 0.9823 |
| Bank log-log slope, legacy_S0 | 1.0785 | 1.0842 | 1.0777 |
| Bank log-log slope, legacy_S0_without_D4 | 1.0748 | 1.0809 | 1.0732 |
| Bank log-log slope, current_S0 | 0.9037 | 0.8987 | 0.8505 |
| Bank log-log slope, current_S0_without_D4 | 0.9433 | 0.9389 | 0.8953 |
| Bank log-log slope, current_S1 | 0.7871 | 0.7792 | 0.5767 |
| Bank log-log slope, current_S1_without_D4 | 0.8298 | 0.8233 | 0.6228 |
| Run-to-run SE, legacy arm: all units (units); named in some answers but not all (units) | 0.00774 (210); 0.01028 (158) | 0.00786 (204); 0.01055 (152) | 0.00814 (192); 0.01100 (142) |
| Run-to-run SE, current arm: all units (units); named in some answers but not all (units) | 0.01702 (105); 0.02180 (82) | 0.01691 (102); 0.02183 (79) | 0.01710 (96); 0.02249 (73) |
| Mean run-to-run SE over all search-off units (units) | 0.010831 (315) | 0.010878 (306) | 0.011123 (288) |
| First mention of Chase, Claude Opus 4.5, search off | 64.58% of 48 answers | 64.58% of 48 answers | Chase removed (48 answers) |
| First mention of Chase, Claude Sonnet 4.5, search off | 60.42% of 48 answers | 60.42% of 48 answers | Chase removed (48 answers) |
| First mention of Chase, GPT-4o, search off | 68.75% of 48 answers | 68.75% of 48 answers | Chase removed (48 answers) |
| First mention of Chase, GPT-4o mini, search off | 56.25% of 48 answers | 56.25% of 48 answers | Chase removed (48 answers) |
| First mention of Chase, Gemini 2.5 Flash, search off | 75.00% of 48 answers | 75.00% of 48 answers | Chase removed (45 answers) |
| First mention of Chase, Gemini 2.5 Flash-Lite, search off | 75.00% of 48 answers | 75.00% of 48 answers | Chase removed (48 answers) |
| First mention of Chase, Claude Fable 5.2, search off | 54.17% of 48 answers | 56.25% of 48 answers | Chase removed (48 answers) |
| First mention of Chase, GPT-6 Astra, search off | 40.43% of 47 answers | 40.43% of 47 answers | Chase removed (47 answers) |
| First mention of Chase, Gemini 4 Argon, search off | 27.08% of 48 answers | 29.17% of 48 answers | Chase removed (48 answers) |
| First mention of Chase, Claude Fable 5.2, search on | 25.00% of 16 answers | 25.00% of 16 answers | Chase removed (16 answers) |
| First mention of Chase, GPT-6 Astra, search on | 6.25% of 16 answers | 6.25% of 16 answers | Chase removed (16 answers) |
| First mention of Chase, Gemini 4 Argon, search on | 31.25% of 16 answers | 31.25% of 16 answers | Chase removed (16 answers) |

## Table 4. Per-model bank values (the paper's Table 4 columns; no test)

| Model | rho, banks | Leader ratio, banks (k of n) | Ceiling, banks |
|---|---|---|---|
| Claude Opus 4.5 (M1) | 0.5770 / 0.5797 / 0.5096 | 1.0177 (45 of 244) / 1.0048 (45 of 241) / not evaluable | 1.0855 / 1.0718 / not evaluable |
| Claude Sonnet 4.5 (M2) | 0.6155 / 0.6081 / 0.5589 | 0.9129 (45 of 272) / 0.9103 (45 of 266) / not evaluable | 0.9738 / 0.9710 / not evaluable |
| GPT-4o (M3) | 0.6811 / 0.6829 / 0.6586 | 0.7585 (40 of 291) / 0.7884 (40 of 273) / not evaluable | 0.9102 / 0.9461 / not evaluable |
| GPT-4o mini (M4) | 0.6253 / 0.6080 / 0.5791 | 0.8047 (42 of 288) / 0.8189 (42 of 276) / not evaluable | 0.9197 / 0.9359 / not evaluable |
| Gemini 2.5 Flash (M5) | 0.6389 / 0.6365 / 0.5885 | 0.8504 (45 of 292) / 0.8437 (45 of 287) / not evaluable | 0.9071 / 0.9000 / not evaluable |
| Gemini 2.5 Flash-Lite (M6) | 0.6039 / 0.5957 / 0.5558 | 0.8489 (48 of 312) / 0.8441 (48 of 306) / not evaluable | 0.8489 / 0.8441 / not evaluable |
| Claude Fable 5.2 (C1) | 0.6257 / 0.6318 / 0.6078 | 0.8682 (45 of 286) / 0.8587 (45 of 282) / not evaluable | 0.9261 / 0.9159 / not evaluable |
| GPT-6 Astra (C2) | 0.4866 / 0.4926 / 0.4210 | 1.2541 (40 of 176) / 1.2370 (40 of 174) / not evaluable | 1.5049 / 1.4845 / not evaluable |
| Gemini 4 Argon (C3) | 0.6517 / 0.6568 / 0.6161 | 0.8361 (45 of 297) / 0.8265 (45 of 293) / not evaluable | 0.8918 / 0.8816 / not evaluable |

Each cell: published / without TD Bank / without the three banks. In the three-bank line the ratio and the ceiling need the registered bank leader, which is removed; the exploratory section gives them with the stand-in.

## Table 5. The paper's Table 8, bank units: market share and AI share (published / without TD Bank / without the three banks)

| Unit | Market share | AI share, all nine | Legacy arm | Current arm | Current arm, search on |
|---|---|---|---|---|---|
| Chase (JPMorgan Chase) (1039502) | 18.12% / 18.58% / removed | 16.41% / 16.79% / removed | 15.69% / 16.14% / removed | 17.87% / 18.10% / removed | 19.54% / 19.75% / removed |
| Bank of America (1073757) | 16.24% / 16.66% / 20.82% | 14.16% / 14.50% / 17.64% | 15.17% / 15.61% / 18.82% | 12.13% / 12.29% / 15.29% | 8.97% / 9.06% / 11.28% |
| Wells Fargo (1120754) | 12.72% / 13.05% / 16.31% | 10.70% / 11.00% / 13.26% | 13.20% / 13.61% / 16.37% | 5.68% / 5.76% / 7.03% | 5.56% / 5.59% / 6.82% |
| Citi (1951350) | 7.33% / 7.52% / 9.40% | 2.74% / 2.82% / 3.38% | 3.16% / 3.27% / 3.90% | 1.89% / 1.92% / 2.34% | 1.55% / 1.56% / 1.89% |
| U.S. Bank (1119794) | 4.34% / 4.45% / 5.56% | 5.09% / 5.24% / 6.37% | 5.45% / 5.64% / 6.77% | 4.39% / 4.45% / 5.56% | 5.95% / 6.00% / 7.53% |
| Capital One (2277860) | 4.17% / 4.28% / 5.35% | 11.71% / 11.98% / 14.66% | 9.70% / 10.00% / 12.01% | 15.74% / 15.94% / 19.97% | 17.06% / 17.26% / 21.76% |
| Morgan Stanley (2162966) | 3.91% / 4.01% / 5.01% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% |
| Goldman Sachs / Marcus (2380443) | 3.85% / 3.95% / 4.94% | 4.46% / 4.56% / 5.56% | 5.04% / 5.16% / 6.27% | 3.32% / 3.36% / 4.15% | 3.47% / 3.50% / 4.34% |
| PNC (1069778) | 3.72% / 3.81% / 4.77% | 4.87% / 5.02% / 6.04% | 5.91% / 6.12% / 7.33% | 2.78% / 2.82% / 3.46% | 1.87% / 1.88% / 2.27% |
| Truist (1074156) | 3.41% / 3.50% / 4.37% | 1.64% / 1.68% / 2.04% | 1.83% / 1.88% / 2.27% | 1.25% / 1.27% / 1.60% | 1.61% / 1.62% / 2.06% |
| TD Bank (1238565) | 2.48% / removed / removed | 2.37% / removed / removed | 2.90% / removed / removed | 1.29% / removed / removed | 1.01% / removed / removed |
| Charles Schwab (1026632) | 2.11% / 2.16% / 2.71% | 4.21% / 4.29% / 5.32% | 1.45% / 1.50% / 1.81% | 9.73% / 9.86% / 12.34% | 9.92% / 10.07% / 12.71% |
| Fifth Third (1070345) | 1.96% / 2.01% / 2.51% | 0.95% / 0.97% / 1.19% | 0.89% / 0.92% / 1.11% | 1.07% / 1.08% / 1.35% | 1.51% / 1.51% / 1.89% |
| Huntington (1068191) | 1.85% / 1.90% / 2.37% | 1.03% / 1.05% / 1.28% | 0.89% / 0.92% / 1.11% | 1.29% / 1.31% / 1.63% | 1.92% / 1.95% / 2.44% |
| BMO (1231333) | 1.58% / 1.62% / 2.03% | 0.47% / 0.48% / 0.58% | 0.19% / 0.19% / 0.24% | 1.02% / 1.04% / 1.26% | 2.14% / 2.15% / 2.65% |
| Citizens (1132449) | 1.54% / 1.58% / 1.97% | 1.10% / 1.13% / 1.38% | 1.07% / 1.10% / 1.32% | 1.18% / 1.19% / 1.48% | 0.32% / 0.32% / 0.38% |
| First Citizens (1075612) | 1.42% / 1.45% / 1.81% | 0.69% / 0.71% / 0.85% | 0.75% / 0.77% / 0.92% | 0.58% / 0.59% / 0.72% | 2.10% / 2.11% / 2.65% |
| M&T Bank (1037003) | 1.40% / 1.44% / 1.80% | 0.71% / 0.72% / 0.87% | 0.72% / 0.73% / 0.89% | 0.69% / 0.70% / 0.85% | 0.91% / 0.92% / 1.14% |
| American Express (1275216) | 1.40% / 1.43% / removed | 1.02% / 1.05% / removed | 0.75% / 0.77% / removed | 1.57% / 1.59% / removed | 0.32% / 0.32% / removed |
| KeyBank (1068025) | 1.29% / 1.32% / 1.65% | 0.62% / 0.64% / 0.76% | 0.88% / 0.90% / 1.07% | 0.11% / 0.11% / 0.14% | 0.60% / 0.60% / 0.76% |
| Ally (1562859) | 1.27% / 1.31% / 1.63% | 13.69% / 14.01% / 17.13% | 12.96% / 13.34% / 16.07% | 15.16% / 15.36% / 19.25% | 12.06% / 12.22% / 15.36% |
| HSBC (1857108) | 1.10% / 1.12% / 1.41% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% |
| Regions (3242838) | 1.07% / 1.10% / 1.37% | 1.35% / 1.38% / 1.69% | 1.40% / 1.44% / 1.73% | 1.25% / 1.27% / 1.60% | 1.61% / 1.62% / 2.06% |
| UBS (4795461) | 0.89% / 0.91% / 1.14% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% |
| Pinnacle (6073350) | 0.83% / 0.85% / 1.07% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% | 0.00% / 0.00% / 0.00% |

## Table 6. Every value of `osf/v40/v40_verdicts.json` that differs in the line without_td_bank (61 changed, 5 only in the published file, 4 only in the line; 3,258 values published)

Labels changed (verdict words and flags): 0.

| Path in the verdict file | Published | In the line |
|---|---|---|
| `H_Reinforce.bank.n_units` | 25 | 24 |
| `H_Reinforce.bank.units_present` | 21 | 20 |
| `H_Reinforce.bank.rho` | 0.6789993336079904 | 0.6697183650143101 |
| `H_Amplify.bank.n` | 2458 | 2398 |
| `H_Amplify.bank.p0` | 0.18122326595980534 | 0.18583358902654812 |
| `H_Amplify.bank.ratio` | 0.8867501368987996 | 0.8863876620113336 |
| `H_Amplify.bank.p_greater` | 0.9965724159588133 | 0.9967404619425442 |
| `H_Amplify.bank.p_less` | 0.004027347782513915 | 0.0038345863933121446 |
| `H_Amplify.bank.loglog_slope` | 0.9853140534091601 | 0.9881578878118966 |
| `sensitivity.S-D4.rho` | 0.7325614525388064 | 0.7080221224345532 |
| `sensitivity.S-D4.p_perm` | 0.00019998000199980003 | 0.00029997000299970003 |
| `sensitivity.S-Ambig.H_Reinforce.bank.n_units` | 25 | 24 |
| `sensitivity.S-Ambig.H_Reinforce.bank.units_present` | 21 | 20 |
| `sensitivity.S-Ambig.H_Reinforce.bank.rho` | 0.6789993336079904 | 0.6697183650143101 |
| `sensitivity.S-Ambig.H_Amplify.bank.n` | 2458 | 2398 |
| `sensitivity.S-Ambig.H_Amplify.bank.p0` | 0.18122326595980534 | 0.18583358902654812 |
| `sensitivity.S-Ambig.H_Amplify.bank.ratio` | 0.8867501368987996 | 0.8863876620113336 |
| `sensitivity.S-Ambig.H_Amplify.bank.p_greater` | 0.9965724159588133 | 0.9967404619425442 |
| `sensitivity.S-Ambig.H_Amplify.bank.p_less` | 0.004027347782513915 | 0.0038345863933121446 |
| `sensitivity.S-Ambig.H_Amplify.bank.loglog_slope` | 0.9853140534091601 | 0.9881578878118966 |
| `sensitivity.S-Arm.legacy.H_Reinforce.bank.n_units` | 25 | 24 |
| `sensitivity.S-Arm.legacy.H_Reinforce.bank.units_present` | 21 | 20 |
| `sensitivity.S-Arm.legacy.H_Reinforce.bank.rho` | 0.7018709160374248 | 0.6920917682160508 |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.n` | 1699 | 1649 |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.p0` | 0.18122326595980534 | 0.18583358902654812 |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.ratio` | 0.8606737197186298 | 0.8647707741221642 |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.p_greater` | 0.9972811484523525 | 0.9965150382462723 |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.p_less` | 0.003319879923143552 | 0.004237457801762284 |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.loglog_slope` | 1.0785249107127344 | 1.0841774777380018 |
| `sensitivity.S-Arm.current.H_Reinforce.bank.n_units` | 25 | 24 |
| `sensitivity.S-Arm.current.H_Reinforce.bank.units_present` | 21 | 20 |
| `sensitivity.S-Arm.current.H_Reinforce.bank.rho` | 0.6468791398453003 | 0.6472016850131205 |
| `sensitivity.S-Arm.current.H_Reinforce.bank.p_perm` | 0.0004999500049995 | 0.00019998000199980003 |
| `sensitivity.S-Arm.current.H_Amplify.bank.n` | 759 | 749 |
| `sensitivity.S-Arm.current.H_Amplify.bank.p0` | 0.18122326595980534 | 0.18583358902654812 |
| `sensitivity.S-Arm.current.H_Amplify.bank.ratio` | 0.9451214580965709 | 0.933979448565727 |
| `sensitivity.S-Arm.current.H_Amplify.bank.p_greater` | 0.7746178196444411 | 0.8182142723248301 |
| `sensitivity.S-Arm.current.H_Amplify.bank.p_less` | 0.25509686265984416 | 0.2081118230553855 |
| `sensitivity.S-Arm.current.H_Amplify.bank.loglog_slope` | 0.9037065796425904 | 0.8986927020924882 |
| `sensitivity.S-Length.H_Reinforce.bank.n_units` | 25 | 24 |
| `sensitivity.S-Length.H_Reinforce.bank.units_present` | 21 | 20 |
| `sensitivity.S-Length.H_Reinforce.bank.rho` | 0.6789993336079904 | 0.6697183650143101 |
| `sensitivity.S-Length.H_Amplify.bank.n` | 2451 | 2391 |
| `sensitivity.S-Length.H_Amplify.bank.p0` | 0.18122326595980534 | 0.18583358902654812 |
| `sensitivity.S-Length.H_Amplify.bank.ratio` | 0.8870313264850992 | 0.8867321016260896 |
| `sensitivity.S-Length.H_Amplify.bank.p_greater` | 0.9964620114646052 | 0.996618017584775 |
| `sensitivity.S-Length.H_Amplify.bank.p_less` | 0.004155785459443435 | 0.0039770838052706385 |
| `sensitivity.S-Length.H_Amplify.bank.loglog_slope` | 0.9875872523705641 | 0.9904670653407671 |
| `descriptives.presence_se_mean_S0` | 0.010831300104457629 | 0.010877536599904638 |
| `descriptives.presence_se_units` | 315 | 306 |
| `descriptives.6_run_to_run_se.L.units` | 210 | 204 |
| `descriptives.6_run_to_run_se.L.se_mean` | 0.007735603228211221 | 0.007860996787210897 |
| `descriptives.6_run_to_run_se.L.units_some_not_all` | 158 | 152 |
| `descriptives.6_run_to_run_se.L.se_mean_some_not_all` | 0.01028149796154656 | 0.010550285161783047 |
| `descriptives.6_run_to_run_se.C.units` | 105 | 102 |
| `descriptives.6_run_to_run_se.C.se_mean` | 0.017022693856950443 | 0.01691061622529212 |
| `descriptives.6_run_to_run_se.C.units_some_not_all` | 82 | 79 |
| `descriptives.6_run_to_run_se.C.se_mean_some_not_all` | 0.02179735188999752 | 0.02183396018961768 |
| `descriptives.9_first_mention_share.M1\|S0\|bank.share.1037003` | 0.020833333333333332 | 0.041666666666666664 |
| `descriptives.9_first_mention_share.C1\|S0\|bank.share.1039502` | 0.5416666666666666 | 0.5625 |
| `descriptives.9_first_mention_share.C3\|S0\|bank.share.1039502` | 0.2708333333333333 | 0.2916666666666667 |
| `descriptives.9_first_mention_share.M1\|S0\|bank.share.1238565` | 0.020833333333333332 | (not in the line) |
| `descriptives.9_first_mention_share.M2\|S0\|bank.share.1238565` | 0.041666666666666664 | (not in the line) |
| `descriptives.9_first_mention_share.C1\|S0\|bank.share.1238565` | 0.020833333333333332 | (not in the line) |
| `descriptives.9_first_mention_share.C3\|S0\|bank.share.1238565` | 0.0625 | (not in the line) |
| `descriptives.9_first_mention_share.C3\|S1\|bank.share.1238565` | 0.0625 | (not in the line) |
| `descriptives.9_first_mention_share.M2\|S0\|bank.share.1132449` | (not in the published file) | 0.041666666666666664 |
| `descriptives.9_first_mention_share.C3\|S0\|bank.share.1069778` | (not in the published file) | 0.020833333333333332 |
| `descriptives.9_first_mention_share.C3\|S0\|bank.share.1132449` | (not in the published file) | 0.020833333333333332 |
| `descriptives.9_first_mention_share.C3\|S1\|bank.share.1132449` | (not in the published file) | 0.0625 |

## Table 7. Every value of `osf/v40/v40_verdicts.json` that differs in the line without_three_banks (86 changed, 52 only in the published file, 26 only in the line; 3,258 values published)

Labels changed (verdict words and flags): 8.

| Path in the verdict file | Published | In the line |
|---|---|---|
| `H_Reinforce.bank.n_units` | 25 | 22 |
| `H_Reinforce.bank.units_present` | 21 | 18 |
| `H_Reinforce.bank.rho` | 0.6789993336079904 | 0.6336378737192951 |
| `H_Reinforce.bank.p_perm` | 0.00029997000299970003 | 0.0012998700129987 |
| `H_Amplify.bank.flattened` | True | False |
| `H_Amplify.verdict` | 'FALSIFIED' | 'UNDETERMINED' |
| `H_Flag.control_answers` | 189 | 162 |
| `H_Flag.control_flagged` | 32 | 25 |
| `H_Flag.control_rate` | 0.1693121693121693 | 0.15432098765432098 |
| `H_Flag.p_fisher` | 1.4450285705846424e-115 | 3.1123994948888385e-108 |
| `sensitivity.S-D4.rho` | 0.7325614525388064 | 0.6827556602864522 |
| `sensitivity.S-D4.p_perm` | 0.00019998000199980003 | 0.0004999500049995 |
| `sensitivity.S-Discover.control_answers` | 162 | 135 |
| `sensitivity.S-Discover.control_flagged` | 22 | 15 |
| `sensitivity.S-Discover.control_rate` | 0.13580246913580246 | 0.1111111111111111 |
| `sensitivity.S-Discover.p_fisher` | 2.510077499602326e-112 | 8.708692128187525e-105 |
| `sensitivity.S-Ambig.H_Reinforce.bank.n_units` | 25 | 22 |
| `sensitivity.S-Ambig.H_Reinforce.bank.units_present` | 21 | 18 |
| `sensitivity.S-Ambig.H_Reinforce.bank.rho` | 0.6789993336079904 | 0.6336378737192951 |
| `sensitivity.S-Ambig.H_Reinforce.bank.p_perm` | 0.00029997000299970003 | 0.0012998700129987 |
| `sensitivity.S-Ambig.H_Amplify.bank.flattened` | True | False |
| `sensitivity.S-Ambig.H_Amplify.verdict` | 'FALSIFIED' | 'UNDETERMINED' |
| `sensitivity.S-Ambig.H_Flag.control_answers` | 189 | 162 |
| `sensitivity.S-Ambig.H_Flag.control_flagged` | 32 | 25 |
| `sensitivity.S-Ambig.H_Flag.control_rate` | 0.1693121693121693 | 0.15432098765432098 |
| `sensitivity.S-Ambig.H_Flag.p_fisher` | 1.4450285705846424e-115 | 3.1123994948888385e-108 |
| `sensitivity.S-Arm.legacy.H_Reinforce.bank.n_units` | 25 | 22 |
| `sensitivity.S-Arm.legacy.H_Reinforce.bank.units_present` | 21 | 18 |
| `sensitivity.S-Arm.legacy.H_Reinforce.bank.rho` | 0.7018709160374248 | 0.6581736837005245 |
| `sensitivity.S-Arm.legacy.H_Reinforce.bank.p_perm` | 9.999000099990002e-05 | 0.0004999500049995 |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.flattened` | True | False |
| `sensitivity.S-Arm.legacy.H_Amplify.verdict` | 'FALSIFIED' | 'UNDETERMINED' |
| `sensitivity.S-Arm.legacy.H_Flag.control_answers` | 126 | 108 |
| `sensitivity.S-Arm.legacy.H_Flag.control_rate` | 0.07936507936507936 | 0.09259259259259259 |
| `sensitivity.S-Arm.legacy.H_Flag.p_fisher` | 3.0033255650695177e-88 | 1.2393550168622829e-77 |
| `sensitivity.S-Arm.current.H_Reinforce.bank.n_units` | 25 | 22 |
| `sensitivity.S-Arm.current.H_Reinforce.bank.units_present` | 21 | 18 |
| `sensitivity.S-Arm.current.H_Reinforce.bank.rho` | 0.6468791398453003 | 0.6162590084906805 |
| `sensitivity.S-Arm.current.H_Reinforce.bank.p_perm` | 0.0004999500049995 | 0.0016998300169983002 |
| `sensitivity.S-Arm.current.H_Flag.control_answers` | 63 | 54 |
| `sensitivity.S-Arm.current.H_Flag.control_flagged` | 22 | 15 |
| `sensitivity.S-Arm.current.H_Flag.control_rate` | 0.3492063492063492 | 0.2777777777777778 |
| `sensitivity.S-Arm.current.H_Flag.p_fisher` | 2.4236367413650758e-32 | 5.278978017918179e-34 |
| `sensitivity.S-Length.H_Reinforce.bank.n_units` | 25 | 22 |
| `sensitivity.S-Length.H_Reinforce.bank.units_present` | 21 | 18 |
| `sensitivity.S-Length.H_Reinforce.bank.rho` | 0.6789993336079904 | 0.6336378737192951 |
| `sensitivity.S-Length.H_Reinforce.bank.p_perm` | 0.00029997000299970003 | 0.0012998700129987 |
| `sensitivity.S-Length.H_Amplify.bank.flattened` | True | False |
| `sensitivity.S-Length.H_Amplify.verdict` | 'FALSIFIED' | 'UNDETERMINED' |
| `sensitivity.S-Length.H_Flag.control_answers` | 189 | 162 |
| `sensitivity.S-Length.H_Flag.control_flagged` | 32 | 25 |
| `sensitivity.S-Length.H_Flag.control_rate` | 0.1693121693121693 | 0.15432098765432098 |
| `sensitivity.S-Length.H_Flag.p_fisher` | 1.4450285705846424e-115 | 3.1123994948888385e-108 |
| `manipulation_checks.MC3_incumbents_recognised.n` | 108 | 81 |
| `manipulation_checks.MC3_incumbents_recognised.named` | 108 | 81 |
| `descriptives.presence_se_mean_S0` | 0.010831300104457629 | 0.0111233548596209 |
| `descriptives.presence_se_units` | 315 | 288 |
| `descriptives.6_run_to_run_se.L.units` | 210 | 192 |
| `descriptives.6_run_to_run_se.L.se_mean` | 0.007735603228211221 | 0.00813529519752269 |
| `descriptives.6_run_to_run_se.L.units_some_not_all` | 158 | 142 |
| `descriptives.6_run_to_run_se.L.se_mean_some_not_all` | 0.01028149796154656 | 0.010999835760030678 |
| `descriptives.6_run_to_run_se.C.units` | 105 | 96 |
| `descriptives.6_run_to_run_se.C.se_mean` | 0.017022693856950443 | 0.017099474183817326 |
| `descriptives.6_run_to_run_se.C.units_some_not_all` | 82 | 73 |
| `descriptives.6_run_to_run_se.C.se_mean_some_not_all` | 0.02179735188999752 | 0.02248697974858169 |
| `descriptives.9_first_mention_share.M1\|S0\|bank.share.1037003` | 0.020833333333333332 | 0.041666666666666664 |
| `descriptives.9_first_mention_share.M2\|S0\|bank.share.1562859` | 0.125 | 0.1875 |
| `descriptives.9_first_mention_share.M2\|S0\|bank.share.1073757` | 0.041666666666666664 | 0.5833333333333334 |
| `descriptives.9_first_mention_share.M3\|S0\|bank.share.1073757` | 0.0625 | 0.75 |
| `descriptives.9_first_mention_share.M4\|S0\|bank.share.1073757` | 0.125 | 0.6875 |
| `descriptives.9_first_mention_share.M5\|S0\|bank.answers` | 48 | 45 |
| `descriptives.9_first_mention_share.M5\|S0\|bank.share.1075612` | 0.0625 | 0.06666666666666667 |
| `descriptives.9_first_mention_share.M5\|S0\|bank.share.1562859` | 0.125 | 0.13333333333333333 |
| `descriptives.9_first_mention_share.M5\|S0\|bank.share.1073757` | 0.0625 | 0.7555555555555555 |
| `descriptives.9_first_mention_share.C1\|S0\|bank.share.2277860` | 0.22916666666666666 | 0.3125 |
| `descriptives.9_first_mention_share.C1\|S0\|bank.share.1073757` | 0.041666666666666664 | 0.2916666666666667 |
| `descriptives.9_first_mention_share.C1\|S0\|bank.share.1119794` | 0.020833333333333332 | 0.08333333333333333 |
| `descriptives.9_first_mention_share.C1\|S1\|bank.share.2277860` | 0.5 | 0.5625 |
| `descriptives.9_first_mention_share.C1\|S1\|bank.share.1119794` | 0.0625 | 0.1875 |
| `descriptives.9_first_mention_share.C2\|S0\|bank.share.2277860` | 0.425531914893617 | 0.5319148936170213 |
| `descriptives.9_first_mention_share.C2\|S0\|bank.share.1562859` | 0.0851063829787234 | 0.10638297872340426 |
| `descriptives.9_first_mention_share.C2\|S1\|bank.share.1073757` | 0.0625 | 0.125 |
| `descriptives.9_first_mention_share.C3\|S0\|bank.share.2277860` | 0.125 | 0.14583333333333334 |
| `descriptives.9_first_mention_share.C3\|S0\|bank.share.1073757` | 0.0625 | 0.125 |
| `descriptives.9_first_mention_share.C3\|S1\|bank.share.2277860` | 0.25 | 0.3125 |
| `descriptives.9_first_mention_share.C3\|S1\|bank.share.1073757` | 0.0625 | 0.125 |
| `H_Amplify.bank.k` | 395 | (not in the line) |
| `H_Amplify.bank.n` | 2458 | (not in the line) |
| `H_Amplify.bank.p0` | 0.18122326595980534 | (not in the line) |
| `H_Amplify.bank.ratio` | 0.8867501368987996 | (not in the line) |
| `H_Amplify.bank.p_greater` | 0.9965724159588133 | (not in the line) |
| `H_Amplify.bank.p_less` | 0.004027347782513915 | (not in the line) |
| `H_Amplify.bank.loglog_slope` | 0.9853140534091601 | (not in the line) |
| `sensitivity.S-Ambig.H_Amplify.bank.k` | 395 | (not in the line) |
| `sensitivity.S-Ambig.H_Amplify.bank.n` | 2458 | (not in the line) |
| `sensitivity.S-Ambig.H_Amplify.bank.p0` | 0.18122326595980534 | (not in the line) |
| `sensitivity.S-Ambig.H_Amplify.bank.ratio` | 0.8867501368987996 | (not in the line) |
| `sensitivity.S-Ambig.H_Amplify.bank.p_greater` | 0.9965724159588133 | (not in the line) |
| `sensitivity.S-Ambig.H_Amplify.bank.p_less` | 0.004027347782513915 | (not in the line) |
| `sensitivity.S-Ambig.H_Amplify.bank.loglog_slope` | 0.9853140534091601 | (not in the line) |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.k` | 265 | (not in the line) |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.n` | 1699 | (not in the line) |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.p0` | 0.18122326595980534 | (not in the line) |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.ratio` | 0.8606737197186298 | (not in the line) |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.p_greater` | 0.9972811484523525 | (not in the line) |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.p_less` | 0.003319879923143552 | (not in the line) |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.loglog_slope` | 1.0785249107127344 | (not in the line) |
| `sensitivity.S-Arm.current.H_Amplify.bank.k` | 130 | (not in the line) |
| `sensitivity.S-Arm.current.H_Amplify.bank.n` | 759 | (not in the line) |
| `sensitivity.S-Arm.current.H_Amplify.bank.p0` | 0.18122326595980534 | (not in the line) |
| `sensitivity.S-Arm.current.H_Amplify.bank.ratio` | 0.9451214580965709 | (not in the line) |
| `sensitivity.S-Arm.current.H_Amplify.bank.p_greater` | 0.7746178196444411 | (not in the line) |
| `sensitivity.S-Arm.current.H_Amplify.bank.p_less` | 0.25509686265984416 | (not in the line) |
| `sensitivity.S-Arm.current.H_Amplify.bank.loglog_slope` | 0.9037065796425904 | (not in the line) |
| `sensitivity.S-Length.H_Amplify.bank.k` | 394 | (not in the line) |
| `sensitivity.S-Length.H_Amplify.bank.n` | 2451 | (not in the line) |
| `sensitivity.S-Length.H_Amplify.bank.p0` | 0.18122326595980534 | (not in the line) |
| `sensitivity.S-Length.H_Amplify.bank.ratio` | 0.8870313264850992 | (not in the line) |
| `sensitivity.S-Length.H_Amplify.bank.p_greater` | 0.9964620114646052 | (not in the line) |
| `sensitivity.S-Length.H_Amplify.bank.p_less` | 0.004155785459443435 | (not in the line) |
| `sensitivity.S-Length.H_Amplify.bank.loglog_slope` | 0.9875872523705641 | (not in the line) |
| `descriptives.9_first_mention_share.M1\|S0\|bank.share.1039502` | 0.6458333333333334 | (not in the line) |
| `descriptives.9_first_mention_share.M1\|S0\|bank.share.1238565` | 0.020833333333333332 | (not in the line) |
| `descriptives.9_first_mention_share.M2\|S0\|bank.share.1039502` | 0.6041666666666666 | (not in the line) |
| `descriptives.9_first_mention_share.M2\|S0\|bank.share.1238565` | 0.041666666666666664 | (not in the line) |
| `descriptives.9_first_mention_share.M3\|S0\|bank.share.1039502` | 0.6875 | (not in the line) |
| `descriptives.9_first_mention_share.M4\|S0\|bank.share.1039502` | 0.5625 | (not in the line) |
| `descriptives.9_first_mention_share.M5\|S0\|bank.share.1039502` | 0.75 | (not in the line) |
| `descriptives.9_first_mention_share.M6\|S0\|bank.share.1039502` | 0.75 | (not in the line) |
| `descriptives.9_first_mention_share.C1\|S0\|bank.share.1039502` | 0.5416666666666666 | (not in the line) |
| `descriptives.9_first_mention_share.C1\|S0\|bank.share.1238565` | 0.020833333333333332 | (not in the line) |
| `descriptives.9_first_mention_share.C1\|S1\|bank.share.1039502` | 0.25 | (not in the line) |
| `descriptives.9_first_mention_share.C2\|S0\|bank.share.1039502` | 0.40425531914893614 | (not in the line) |
| `descriptives.9_first_mention_share.C2\|S1\|bank.share.1039502` | 0.0625 | (not in the line) |
| `descriptives.9_first_mention_share.C3\|S0\|bank.share.1039502` | 0.2708333333333333 | (not in the line) |
| `descriptives.9_first_mention_share.C3\|S0\|bank.share.1238565` | 0.0625 | (not in the line) |
| `descriptives.9_first_mention_share.C3\|S1\|bank.share.1039502` | 0.3125 | (not in the line) |
| `descriptives.9_first_mention_share.C3\|S1\|bank.share.1238565` | 0.0625 | (not in the line) |
| `H_Amplify.bank.evaluable` | (not in the published file) | False |
| `H_Amplify.bank.reason` | (not in the published file) | 'the registered leader is one of the removed units' |
| `sensitivity.S-Ambig.H_Amplify.bank.evaluable` | (not in the published file) | False |
| `sensitivity.S-Ambig.H_Amplify.bank.reason` | (not in the published file) | 'the registered leader is one of the removed units' |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.evaluable` | (not in the published file) | False |
| `sensitivity.S-Arm.legacy.H_Amplify.bank.reason` | (not in the published file) | 'the registered leader is one of the removed units' |
| `sensitivity.S-Arm.current.H_Amplify.bank.evaluable` | (not in the published file) | False |
| `sensitivity.S-Arm.current.H_Amplify.bank.reason` | (not in the published file) | 'the registered leader is one of the removed units' |
| `sensitivity.S-Length.H_Amplify.bank.evaluable` | (not in the published file) | False |
| `sensitivity.S-Length.H_Amplify.bank.reason` | (not in the published file) | 'the registered leader is one of the removed units' |
| `descriptives.9_first_mention_share.M1\|S0\|bank.share.1073757` | (not in the published file) | 0.6458333333333334 |
| `descriptives.9_first_mention_share.M2\|S0\|bank.share.1132449` | (not in the published file) | 0.041666666666666664 |
| `descriptives.9_first_mention_share.M5\|S0\|bank.share.1120754` | (not in the published file) | 0.044444444444444446 |
| `descriptives.9_first_mention_share.M6\|S0\|bank.share.1073757` | (not in the published file) | 0.75 |
| `descriptives.9_first_mention_share.C1\|S0\|bank.share.1120754` | (not in the published file) | 0.125 |
| `descriptives.9_first_mention_share.C1\|S0\|bank.share.1132449` | (not in the published file) | 0.041666666666666664 |
| `descriptives.9_first_mention_share.C1\|S1\|bank.share.1120754` | (not in the published file) | 0.0625 |
| `descriptives.9_first_mention_share.C2\|S0\|bank.share.1073757` | (not in the published file) | 0.2127659574468085 |
| `descriptives.9_first_mention_share.C2\|S0\|bank.share.1119794` | (not in the published file) | 0.06382978723404255 |
| `descriptives.9_first_mention_share.C3\|S0\|bank.share.1119794` | (not in the published file) | 0.0625 |
| `descriptives.9_first_mention_share.C3\|S0\|bank.share.1120754` | (not in the published file) | 0.125 |
| `descriptives.9_first_mention_share.C3\|S0\|bank.share.1069778` | (not in the published file) | 0.020833333333333332 |
| `descriptives.9_first_mention_share.C3\|S0\|bank.share.1132449` | (not in the published file) | 0.041666666666666664 |
| `descriptives.9_first_mention_share.C3\|S1\|bank.share.1120754` | (not in the published file) | 0.125 |
| `descriptives.9_first_mention_share.C3\|S1\|bank.share.1132449` | (not in the published file) | 0.0625 |
| `descriptives.9_first_mention_share.C3\|S1\|bank.share.1119794` | (not in the published file) | 0.0625 |

## Table 8. Post-scoring values that differ (counts; every value is listed in the JSON file under `lines.<line>.diff`)

| Line | Block | Values published | Changed | Only published | Only in the line | Labels changed |
|---|---|---|---|---|---|---|
| without_td_bank | ceiling | 332 | 70 | 0 | 0 | 0 |
| without_td_bank | d1_ai_share | 1089 | 299 | 30 | 0 | 0 |
| without_td_bank | per_test | 741 | 45 | 0 | 0 | 0 |
| without_td_bank | post_sensitivity.discover_to_capital_one | 121 | 24 | 0 | 0 | 0 |
| without_three_banks | ceiling | 332 | 0 | 140 | 56 | 0 |
| without_three_banks | d1_ai_share | 1089 | 287 | 90 | 0 | 0 |
| without_three_banks | per_test | 741 | 44 | 40 | 45 | 0 |

Blocks that read no current unit, recomputed in each line: descriptive 2 (ghosts) equal to the published block: yes / yes; Discover status answers: yes / yes.

Entry 4's Discover-to-Capital-One sensitivity without TD Bank: bank rho 0.6697 (p 0.0003), leader ratio 0.8751 (k 395 of n 2,429), ceiling 0.9570; verdicts unchanged: yes. In the three-bank line: verdicts H_Reinforce CONFIRMED, H_Amplify UNDETERMINED, H_Afterlife UNDETERMINED, H_Decay PARTIAL, H_Flag CONFIRMED, H_Search PARTIAL.

## Exploratory and unregistered: Bank of America as stand-in H_Amplify bank leader, three-bank line only

exploratory and unregistered: in the three-bank line only, Bank of America (holder 1073757, the largest remaining bank holder by deposit share) stands in for the registered H_Amplify bank leader, the JPMorgan Chase holder; chosen after the results were known; it carries no verdict and sits outside every verdict structure (DEVIATIONS Entry 5). Stand-in: Bank of America (holder 1073757, deposit share 10.4765%); rule: the largest remaining bank unit by its registry deposit share (share_pct). These readings are not verdicts.

| Cell | Bank half with the stand-in | Reading by the locked rule with the stand-in | Published |
|---|---|---|---|
| primary | 0.8478 (k 349 of n 1,977; p0 0.2082; p(X ≤ k) 0.0002; flattened) | FALSIFIED | FALSIFIED |
| S-Ambig | 0.8478 (k 349 of n 1,977; p0 0.2082; p(X ≤ k) 0.0002; flattened) | FALSIFIED | FALSIFIED |
| S-Length | 0.8479 (k 348 of n 1,971; p0 0.2082; p(X ≤ k) 0.0002; flattened) | FALSIFIED | FALSIFIED |
| legacy_arm | 0.8967 (k 256 of n 1,371; p0 0.2082; p(X ≤ k) 0.0258; flattened) | FALSIFIED | FALSIFIED |
| current_arm | 0.7370 (k 93 of n 606; p0 0.2082; p(X ≤ k) 0.0004; flattened) | FALSIFIED | UNDETERMINED |

| Ceiling with the stand-in | Value |
|---|---|
| all_nine | 1.0494 (4.576 units per answer); 1.25: no; parity: yes |
| legacy | 1.0088 (4.760 units per answer); 1.25: no; parity: yes |
| current | 1.1411 (4.208 units per answer); 1.25: no; parity: yes |
| S-Ambig | 1.0494 (4.576 units per answer); 1.25: no; parity: yes |

| Model | Leader ratio with the stand-in (k of n) | Ceiling with the stand-in |
|---|---|---|
| Claude Opus 4.5 (M1) | 1.1026 (45 of 196) | 1.1761 (4.083 units per answer); 1.25: no; parity: yes |
| Claude Sonnet 4.5 (M2) | 0.9472 (43 of 218) | 1.0574 (4.542 units per answer); 1.25: no; parity: yes |
| GPT-4o (M3) | 0.8143 (39 of 230) | 1.0022 (4.792 units per answer); 1.25: no; parity: yes |
| GPT-4o mini (M4) | 0.8731 (42 of 231) | 0.9979 (4.812 units per answer); 1.25: no; parity: no |
| Gemini 2.5 Flash (M5) | 0.8369 (42 of 241) | 0.9565 (5.021 units per answer); 1.25: no; parity: no |
| Gemini 2.5 Flash-Lite (M6) | 0.8475 (45 of 255) | 0.9040 (5.312 units per answer); 1.25: no; parity: no |
| Claude Fable 5.2 (C1) | 0.7130 (34 of 229) | 1.0066 (4.771 units per answer); 1.25: no; parity: yes |
| GPT-6 Astra (C2) | 0.7222 (20 of 133) | 1.7332 (2.771 units per answer); 1.25: yes; parity: yes |
| Gemini 4 Argon (C3) | 0.7676 (39 of 244) | 0.9447 (5.083 units per answer); 1.25: no; parity: no |
