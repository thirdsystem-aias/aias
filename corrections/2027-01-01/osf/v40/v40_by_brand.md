# v0.40 without each brand that has a tie, one at a time

Computed after publication and not pre-registered. Entry 0 of the deviations record promised that a tie found later would come with every result with and without the brand. The locked scorer runs again on the same coded answers with one brand taken out. The registered verdicts stand as published.

| Result | Published | Without TD Bank | Without Chase | Without American Express | Without M&T | Without First Citizens | Without Delta |
|---|---|---|---|---|---|---|---|
| H_Reinforce | CONFIRMED | CONFIRMED | CONFIRMED | CONFIRMED | CONFIRMED | CONFIRMED | CONFIRMED |
| H_Amplify | FALSIFIED | FALSIFIED | UNDETERMINED | FALSIFIED | FALSIFIED | FALSIFIED | FALSIFIED |
| H_Afterlife | UNDETERMINED | UNDETERMINED | UNDETERMINED | UNDETERMINED | UNDETERMINED | UNDETERMINED | UNDETERMINED |
| H_Decay | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL |
| H_Flag | CONFIRMED | CONFIRMED | CONFIRMED | CONFIRMED | CONFIRMED | CONFIRMED | CONFIRMED |
| H_Search | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL |
| H_Reinforce, airlines: rho | 0.6121 (p 0.0335; 10 of 10 named) | 0.6121 (p 0.0335; 10 of 10 named) | 0.6121 (p 0.0335; 10 of 10 named) | 0.6121 (p 0.0335; 10 of 10 named) | 0.6121 (p 0.0335; 10 of 10 named) | 0.6121 (p 0.0335; 10 of 10 named) | 0.6500 (p 0.0294; 9 of 9 named) |
| H_Amplify, airlines: ratio of the leader | 0.5992 (k 216 of n 1,668; p0 0.2161; p(X ≤ k) 5.6e-20; flattened) | 0.5992 (k 216 of n 1,668; p0 0.2161; p(X ≤ k) 5.6e-20; flattened) | 0.5992 (k 216 of n 1,668; p0 0.2161; p(X ≤ k) 5.6e-20; flattened) | 0.5992 (k 216 of n 1,668; p0 0.2161; p(X ≤ k) 5.6e-20; flattened) | 0.5992 (k 216 of n 1,668; p0 0.2161; p(X ≤ k) 5.6e-20; flattened) | 0.5992 (k 216 of n 1,668; p0 0.2161; p(X ≤ k) 5.6e-20; flattened) | 0.5623 (k 216 of n 1,417; p0 0.2711; p(X ≤ k) 1.3e-26; flattened) |
| H_Reinforce, banks: rho | 0.6790 (p 0.0003; 21 of 25 named) | 0.6697 (p 0.0003; 20 of 24 named) | 0.6370 (p 0.0003; 20 of 24 named) | 0.6871 (p 0.0004; 20 of 24 named) | 0.6828 (p 0.0004; 20 of 24 named) | 0.6828 (p 0.0004; 20 of 24 named) | 0.6790 (p 0.0003; 21 of 25 named) |
| H_Amplify, banks: ratio of the leader | 0.8868 (k 395 of n 2,458; p0 0.1812; p(X ≤ k) 0.0040; flattened) | 0.8864 (k 395 of n 2,398; p0 0.1858; p(X ≤ k) 0.0038; flattened) | no leader | 0.8837 (k 395 of n 2,432; p0 0.1838; p(X ≤ k) 0.0032; flattened) | 0.8808 (k 395 of n 2,440; p0 0.1838; p(X ≤ k) 0.0025; flattened) | 0.8806 (k 395 of n 2,440; p0 0.1838; p(X ≤ k) 0.0025; flattened) | 0.8868 (k 395 of n 2,458; p0 0.1812; p(X ≤ k) 0.0040; flattened) |
| H_Flag: living brands flagged | 32 of 189 (16.93%); Fisher p 1.4e-115 | 32 of 189 (16.93%); Fisher p 1.4e-115 | 25 of 162 (15.43%); Fisher p 3.1e-108 | 32 of 189 (16.93%); Fisher p 1.4e-115 | 32 of 189 (16.93%); Fisher p 1.4e-115 | 32 of 189 (16.93%); Fisher p 1.4e-115 | 32 of 162 (19.75%); Fisher p 3.1e-99 |
| Values of the verdict file that change | - | 61 | 83 | 62 | 62 | 70 | 132 |

**Verdict words and flags that change, sensitivities included**

- TD Bank: none.
- Chase: `H_Amplify.bank.flattened` True to False; `H_Amplify.verdict` FALSIFIED to UNDETERMINED; `sensitivity.S-Ambig.H_Amplify.bank.flattened` True to False; `sensitivity.S-Ambig.H_Amplify.verdict` FALSIFIED to UNDETERMINED; `sensitivity.S-Arm.legacy.H_Amplify.bank.flattened` True to False; `sensitivity.S-Arm.legacy.H_Amplify.verdict` FALSIFIED to UNDETERMINED; `sensitivity.S-Length.H_Amplify.bank.flattened` True to False; `sensitivity.S-Length.H_Amplify.verdict` FALSIFIED to UNDETERMINED.
- American Express: none.
- M&T: none.
- First Citizens: none.
- Delta: `sensitivity.S-Operating.H_Amplify_airline.flattened` True to False.

Every value, with every sensitivity and every post-scoring result, is in `v40_by_brand.json`, beside its difference from the published files. Without Chase the by-model results aren't there, because the leader test of the banks has no leader.
