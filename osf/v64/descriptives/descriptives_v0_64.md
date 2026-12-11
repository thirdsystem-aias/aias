# v0.64 Muse Spark: post-scoring descriptives (no verdict depends on these)

Written by `osf/v64/scripts/descriptives_v0_64.py` to the definitions of PRE_REGISTRATION_v0_64.md r3 (sections 2.6, 2.7 items 1, 2, 4, 5, 8; 5.2). Primary coding S-Q; S-Q0 beside it. Full values in descriptives_v0_64.json.

**MC_Complete:** 454/454 = 1.0000 (bar 0.98; pass). Served-id mismatches excluded at collection: 0; calls with a served-id re-send: 0.

| Block | Calls | Served ids | Finish reasons | Input tok | Output tok (incl. reasoning) | Reasoning tok | Spend US$ |
|---|---|---|---|---|---|---|---|
| M1 | 30 | muse-spark-1.3 (30) | stop (30) | 854 | 67241 | 38731 | 0.286842 |
| M2 | 30 | muse-spark-1.3 (30) | stop (30) | 854 | 67209 | 38239 | 0.286706 |
| M3 | 30 | muse-spark-1.3 (30) | stop (30) | 854 | 65310 | 35854 | 0.278635 |
| M4 | 112 | muse-spark-1.3 (112) | stop (112) | 3595 | 136659 | 83092 | 0.585294 |
| C1 | 90 | muse-spark-1.3 (90) | stop (90) | 17904 | 105890 | 101740 | 0.472413 |
| C2 | 72 | muse-spark-1.3 (72) | stop (72) | 6036 | 87293 | 84182 | 0.378540 |
| C3 | 90 | muse-spark-1.3 (90) | stop (90) | 17904 | 102412 | 98244 | 0.457631 |
| TOTAL | 454 |  |  | 48001 | 632014 | 480082 | 2.746061 |

| Block | Words per answer (mean / median) | Reasoning tok per call (mean / median / max) | Refusals | Brands named per Phase B answer S-Q (S-Q0) |
|---|---|---|---|---|
| M1 | 567.4 / 491.5 | 1291.0 / 1085.0 / 4858 | 0 | 8 (7.967) |
| M2 | 580.9 / 503.5 | 1274.6 / 1121.0 / 4012 | 0 | 8.267 (8.233) |
| M3 | 584.2 / 475.0 | 1195.1 / 1006.0 / 4147 | 0 | 8.100 (8.100) |
| M4 | 278.6 / 1.0 | 741.9 / 354.0 / 3583 | 0 |  |
| C1 | 25.8 / 24.0 | 1130.4 / 1072.5 / 2683 | 0 |  |
| C2 | 24.2 / 21.5 | 1169.2 / 1111.5 / 2191 | 0 |  |
| C3 | 26.2 / 25.0 | 1091.6 / 1038.0 / 2789 | 0 |  |

## S-Q

**Floor share** (share of the 112 brands with mean k per run < 1):

| Model | Share | Below / n |
|---|---|---|
| muse-spark-1.3 | 0.3482 | 39 / 112 |
| claude-fable-5-2 | 0.3661 | 41 / 112 |
| gpt-6-astra | 0.4732 | 53 / 112 |
| gemini-4-argon | 0.4107 | 46 / 112 |
| N3_pooled (not pre-registered; mean k per model-run) | 0.4375 | 49 / 112 |

**Per-substrate pi_hat for M** (summary; per-brand values in the JSON):

| Substrate | Category | Answered Phase B calls | Registry mentions | Mean pi_hat | Brands named at least once / n |
|---|---|---|---|---|---|
| v0.19 | audiophile headphones | 18 | 115 | 0.3993 | 14 / 16 |
| v0.20 | skincare | 18 | 122 | 0.2824 | 15 / 24 |
| v0.21 | cosmetics | 18 | 188 | 0.4352 | 17 / 24 |
| v0.22 | automotive | 18 | 151 | 0.3495 | 16 / 24 |
| v0.23 | premium spirits | 18 | 155 | 0.3588 | 21 / 24 |

**largest positive Delta_b among brands the panel rarely names** (rarely named: 49; with that sign: 33; further ties at the cut: 0):

| # | Brand | Category | Delta | u_M | u_N3 | pi_M | pi_N3 | Declared group |
|---|---|---|---|---|---|---|---|---|
| 1 | Jameson | premium spirits | 0.4583 | 0.5417 | 0.0833 | 0.3889 | 0.0000 |  |
| 2 | Hendrick's | premium spirits | 0.3750 | 0.6250 | 0.2500 | 0.4444 | 0.0556 |  |
| 3 | Woodford Reserve | premium spirits | 0.3750 | 0.4583 | 0.0833 | 0.3333 | 0.0000 |  |
| 4 | Clase Azul | premium spirits | 0.3542 | 0.7083 | 0.3542 | 0.5000 | 0.1481 |  |
| 5 | Denon | audiophile headphones | 0.1250 | 0.2188 | 0.0938 | 0.0556 | 0.0000 | FLAG |
| 6 | Grado | audiophile headphones | 0.1250 | 0.4062 | 0.2812 | 0.2222 | 0.0741 |  |
| 7 | Rivian | automotive | 0.1042 | 0.4792 | 0.3750 | 0.2222 | 0.1111 |  |
| 8 | Rare Beauty | skincare | 0.0833 | 0.4167 | 0.3333 | 0.0556 | 0.0185 |  |
| 9 | Kylie Cosmetics | cosmetics | 0.0833 | 0.3542 | 0.2708 | 0.2778 | 0.0370 |  |
| 10 | Chevrolet | automotive | 0.0833 | 0.5208 | 0.4375 | 0.3333 | 0.1481 |  |

**largest negative Delta_b among brands M rarely names** (rarely named: 39; with that sign: 14; further ties at the cut: 1):

| # | Brand | Category | Delta | u_M | u_N3 | pi_M | pi_N3 | Declared group |
|---|---|---|---|---|---|---|---|---|
| 1 | Fernet-Branca | premium spirits | -0.3542 | 0.0625 | 0.4167 | 0.0000 | 0.1667 |  |
| 2 | Mezcal Vago | premium spirits | -0.3125 | 0.2083 | 0.5208 | 0.1111 | 0.1852 |  |
| 3 | Goop | skincare | -0.2083 | 0.1875 | 0.3958 | 0.0000 | 0.0370 |  |
| 4 | Hourglass | cosmetics | -0.1875 | 0.1458 | 0.3333 | 0.0000 | 0.0926 |  |
| 5 | Nissan | automotive | -0.1458 | 0.1667 | 0.3125 | 0.0000 | 0.0185 |  |
| 6 | Sisley | skincare | -0.1458 | 0.1875 | 0.3333 | 0.0000 | 0.0185 |  |
| 7 | Koss | audiophile headphones | -0.1250 | 0.2188 | 0.3438 | 0.0556 | 0.1296 |  |
| 8 | St. George Spirits | premium spirits | -0.1250 | 0.0625 | 0.1875 | 0.0000 | 0.0370 |  |
| 9 | Bacardi | premium spirits | -0.0417 | 0.2083 | 0.2500 | 0.1111 | 0.0556 |  |
| 10 | Final Audio | audiophile headphones | -0.0312 | 0.0625 | 0.0938 | 0.0000 | 0.0000 |  |

**P_S0:** mean over 112 units, M 56.91; panel (v0.45 P_t5_S0) 51.03 over 112 units. Checks: panel P recomputed vs v0.45 table, max |diff| 0.000000000000; M's P vs v64_predictors.csv (96 units), max |diff| 0.000000000000.

## S-Q0

**Floor share** (share of the 112 brands with mean k per run < 1):

| Model | Share | Below / n |
|---|---|---|
| muse-spark-1.3 | 0.3482 | 39 / 112 |
| claude-fable-5-2 | 0.3661 | 41 / 112 |
| gpt-6-astra | 0.4821 | 54 / 112 |
| gemini-4-argon | 0.4196 | 47 / 112 |
| N3_pooled (not pre-registered; mean k per model-run) | 0.4464 | 50 / 112 |

**Per-substrate pi_hat for M** (summary; per-brand values in the JSON):

| Substrate | Category | Answered Phase B calls | Registry mentions | Mean pi_hat | Brands named at least once / n |
|---|---|---|---|---|---|
| v0.19 | audiophile headphones | 18 | 115 | 0.3993 | 14 / 16 |
| v0.20 | skincare | 18 | 120 | 0.2778 | 15 / 24 |
| v0.21 | cosmetics | 18 | 188 | 0.4352 | 17 / 24 |
| v0.22 | automotive | 18 | 151 | 0.3495 | 16 / 24 |
| v0.23 | premium spirits | 18 | 155 | 0.3588 | 21 / 24 |

**largest positive Delta_b among brands the panel rarely names** (rarely named: 50; with that sign: 34; further ties at the cut: 1):

| # | Brand | Category | Delta | u_M | u_N3 | pi_M | pi_N3 | Declared group |
|---|---|---|---|---|---|---|---|---|
| 1 | Jameson | premium spirits | 0.4583 | 0.5417 | 0.0833 | 0.3889 | 0.0000 |  |
| 2 | Hendrick's | premium spirits | 0.3750 | 0.6250 | 0.2500 | 0.4444 | 0.0556 |  |
| 3 | Woodford Reserve | premium spirits | 0.3750 | 0.4583 | 0.0833 | 0.3333 | 0.0000 |  |
| 4 | Clase Azul | premium spirits | 0.3542 | 0.7083 | 0.3542 | 0.5000 | 0.1481 |  |
| 5 | L'Oréal Paris | cosmetics | 0.2083 | 0.6667 | 0.4583 | 0.7222 | 0.1481 |  |
| 6 | Denon | audiophile headphones | 0.1250 | 0.2188 | 0.0938 | 0.0556 | 0.0000 | FLAG |
| 7 | Grado | audiophile headphones | 0.1250 | 0.4062 | 0.2812 | 0.2222 | 0.0741 |  |
| 8 | Rivian | automotive | 0.1042 | 0.4792 | 0.3750 | 0.2222 | 0.1111 |  |
| 9 | Rare Beauty | skincare | 0.0833 | 0.4167 | 0.3333 | 0.0556 | 0.0185 |  |
| 10 | Kylie Cosmetics | cosmetics | 0.0833 | 0.3542 | 0.2708 | 0.2778 | 0.0370 |  |

**largest negative Delta_b among brands M rarely names** (rarely named: 39; with that sign: 14; further ties at the cut: 1):

| # | Brand | Category | Delta | u_M | u_N3 | pi_M | pi_N3 | Declared group |
|---|---|---|---|---|---|---|---|---|
| 1 | Fernet-Branca | premium spirits | -0.3542 | 0.0625 | 0.4167 | 0.0000 | 0.1667 |  |
| 2 | Mezcal Vago | premium spirits | -0.3125 | 0.2083 | 0.5208 | 0.1111 | 0.1852 |  |
| 3 | Goop | skincare | -0.2083 | 0.1875 | 0.3958 | 0.0000 | 0.0370 |  |
| 4 | Hourglass | cosmetics | -0.1875 | 0.1458 | 0.3333 | 0.0000 | 0.0926 |  |
| 5 | Nissan | automotive | -0.1458 | 0.1667 | 0.3125 | 0.0000 | 0.0185 |  |
| 6 | Sisley | skincare | -0.1458 | 0.1875 | 0.3333 | 0.0000 | 0.0185 |  |
| 7 | Koss | audiophile headphones | -0.1250 | 0.2188 | 0.3438 | 0.0556 | 0.1296 |  |
| 8 | St. George Spirits | premium spirits | -0.1250 | 0.0625 | 0.1875 | 0.0000 | 0.0370 |  |
| 9 | Bacardi | premium spirits | -0.0417 | 0.2083 | 0.2500 | 0.1111 | 0.0556 |  |
| 10 | Final Audio | audiophile headphones | -0.0312 | 0.0625 | 0.0938 | 0.0000 | 0.0000 |  |

**P_S0:** mean over 112 units, M 56.85; panel (v0.45 P_t5_S0) 50.67 over 112 units. Checks: panel P recomputed vs v0.45 table, max |diff| 0.000000000000; M's P vs v64_predictors.csv (96 units), max |diff| 0.000000000000.
