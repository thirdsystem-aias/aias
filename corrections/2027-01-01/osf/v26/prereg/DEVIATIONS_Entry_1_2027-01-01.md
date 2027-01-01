## Entry 1 (post hoc, posted January 1, 2027): product attribution, category and absence in the sales-rank collection

**Written:** drafted December 5, 2026, completed December 23, 2026, posted January 1, 2027, after scoring (May 28, 2026) and publication (SSRN 6847678). Post hoc: this entry records departures found by an audit of December 3, 2026. It changes no data, no locked file and no registered verdict.

**How it was found:** a review of the SSRN revision in progress noticed product titles that name other brands. Two separate codings of the 104 recorded titles (the two absent rows have none) followed on December 3, 2026; the second coder wrote and hashed its rule and its codes before it opened the first coder's work.

### What the pre-registration says (tag v0.26-prereg-r1, commit 5a512dc)

- Content module, `best_of_n_rule`: "For each brand, retain the single product with the lowest (best) BSR among all products attributed to that brand in the relevant Amazon category."
- Acquisition protocol (prereg/v0_26_mega_prompt.md), Step 2: "Identify products attributed to the target brand (brand name in title or "by {brand}" attribution)". Step 4: "Check 1–2 additional products from the same brand" and "Retain the single product with the lowest (best) BSR in the target category".
- Step 5 codes a brand absent for zero results, for "Only third-party/gray-market listings (not brand-authorized)", or for results in another category only.
- Post-acquisition check 4 (category alignment): the "BSR category string contains the pre-registered category anchor".

### What was done

The data were produced by the logic of the deposited script (scripts/acquire_bsr_v26.py at dd90956; every listed row's `listing_url` has the form that version writes). It collected the first five result cards of each search (`for card in result_cards[:5]:`), opened the first three (`for asin in asins[:3]:`) and kept the lowest rank among them (`if best_bsr is None or bsr_data["bsr_rank"] < best_bsr:`). Nothing in it compares the product, its title or its seller with the brand. It records the first rank match on each page (`# Take the first match (usually the broadest category)`), and it writes "Products found but no BSR extracted" when no rank is read. The pre-acquisition version (c564926) has the same take-three, keep-the-lowest rule.

### What was found

| Category | Listed | Brand's own product (coding 1 / 2) | Another brand's product (1 / 2) | No maker, or name as style word (1 / 2) |
|---|---|---|---|---|
| Kitchen knives (v0.16 registry) | 25 | 17 / 17 | 7 / 7 | 1 / 1 |
| Audiophile headphones (v0.19) | 16 | 12 / 11 | 4 / 5 | 0 / 0 |
| Skincare (v0.20) | 23 | 19 / 19 | 4 / 4 | 0 / 0 |
| Cosmetics (v0.21) | 24 | 18 / 18 | 4 / 4 | 2 / 2 |
| Analysed, total | 88 | 66 / 65 | 19 / 20 | 3 / 3 |
| Premium kitchenware (v0.17, dropped at Entry 0) | 16 | 10 / 10 | 4 / 4 | 2 / 2 |

- 22 (coding 1) or 23 (coding 2) of the 88 analysed rows aren't the listed brand's own product. Agreement: 87 of 88 analysed rows (Cohen's kappa 0.971), 103 of 104 listed rows (0.977). The one difference is row 49, Stax, "Edifier STAX Spirit S5", a boundary case because Edifier owns Stax. The rows are listed in the note v26/CORRECTION_NOTE_2027-01-01.pdf.
- One product, ASIN B01DDBJF12 (an imarku chef's knife, BSR 963, the best rank in the knife panel), is the row for both CCK Chan Chi Kee (C_P 5) and Hengtai (C_P 0).
- None of the 104 listed rows carries its pre-registered category anchor (Kitchen Knives & Accessories, Cookware, Over-Ear Headphones, Skin Care, Makeup). The recorded categories are top-level lists: knives 25 Kitchen & Dining; headphones 13 Electronics and 3 Musical Instruments; skincare 23 Beauty & Personal Care; cosmetics 23 Beauty & Personal Care and 1 Grocery & Gourmet Food; kitchenware 14 Kitchen & Dining, 1 Home & Kitchen, 1 Health & Household. Check 4 fails on every row, and ranks from different top-level lists aren't on one scale.
- Both rows coded absent (row 15, Nogent (Goyon-Chazeau); row 66, Clé de Peau Beauté) read "Products found but no BSR extracted". They're extraction failures, which meet none of the pre-registered absence conditions, so the study has no registered absence.
- The paper (section 2.4) says "The best-of-N rule retained the single lowest (best) BSR among all products attributed to the brand", which states the pre-registered rule; the script didn't apply it.

A third reading on December 23, 2026, rejected 21 rows, the ones that both earlier codings also reject. It left Laguiole and Stax as doubtful, with Zwilling J.A. Henckels (the company's HENCKELS line) and Huda Beauty (its own product, ranked in Grocery & Gourmet Food). The public texts give 21. All codings were made by AI sessions; no person coded the titles.

### Effect on the registered tests (post hoc)

Both coders ran the locked scorer (scripts/score_v26.py, SHA-256 7dcb320d… at f89bb13 and at tag v0.26-prereg-r2) unchanged on copies of the per-category files with the rows deleted. On the unchanged files it reproduces osf/v26/v26_verdicts.json byte for byte (d69e00736ca509b9…). The scorer recomputes the within-category percentiles on the rows that remain, as in the published run. Intervals are the coders' own (Fisher z with the Bonett-Wright standard error), post hoc. In the table, (b) is a row whose title names another brand as maker, and (c) one whose title names no maker or uses the brand's name only as a style word.

| Statistic | Published | Without coding 1 (b) and (c), 22 rows | Without coding 2 (b) and (c), 23 rows | Without (b) only: coding 1, 19 rows / coding 2, 20 rows |
|---|---|---|---|---|
| Kitchen knives ρ (p, n) | +0.0482 (0.819, 25) | −0.3476 (0.172, 17) | −0.3476 (0.172, 17) | −0.3385 (0.169, 18), both |
| Headphones ρ (p, n) | −0.1163 (0.668, 16) | −0.0582 (0.857, 12) | +0.0925 (0.787, 11) | −0.0582 (0.857, 12) / +0.0925 (0.787, 11) |
| Skincare ρ (p, n) | +0.0493 (0.823, 23) | +0.0249 (0.919, 19) | +0.0249 (0.919, 19) | +0.0249 (0.919, 19), both |
| Cosmetics n (ceiling, no ρ) | 24 | 18 | 18 | 20, both |
| H_PV_Primary | FALSIFIED, 0 of 3 | FALSIFIED, 0 of 3 | FALSIFIED, 0 of 3 | FALSIFIED, 0 of 3 |
| Pooled ρ (p, n) | −0.0002 (0.998, 88) | −0.1206 (0.335, 66) | −0.0865 (0.493, 65) | −0.1211 (0.321, 69) / −0.0868 (0.482, 68) |
| Pooled 95% interval | −0.210 to 0.209 | −0.353 to 0.126 | −0.324 to 0.161 | −0.35 to 0.12 / −0.319 to 0.155 |
| H_PV_Pooled | FALSIFIED | FALSIFIED | FALSIFIED | FALSIFIED |
| H_PV_CellA: U, one-sided p, medians, n | 516.0, 0.493, 51.09 vs 54.00, 74 vs 14: FALSIFIED | 226.0, 0.288, 52.63 vs 57.89, 57 vs 9: FALSIFIED | 219.5, 0.272, 52.79 vs 57.89, 56 vs 9: FALSIFIED | 238.0, 0.287 / 231.5, 0.272: FALSIFIED |
| H_PV_Absent | UNDETERMINED (2) | UNDETERMINED | UNDETERMINED | UNDETERMINED |

Without the 21 rows alone: knives −0.3385 (0.169, 18), headphones −0.0582 (0.857, 12), skincare +0.0249 (0.919, 19), pooled −0.1231 (0.321, 67), interval −0.354 to 0.122. Without those and the four doubtful rows: −0.3031 (0.254, 16), +0.0925 (0.787, 11), +0.0249 (0.919, 19), pooled −0.0708 (0.581, 63), interval −0.313 to 0.180.

No v0.26 label changes. The labels can't be relied on in either direction.

Direction. The recorded rank for a substituted row is the best among the up to three results the script opened, so against any own product among them it can only make the brand look like a better seller. Across the data, the substituted rows sit at a median within-category percentile of 38.83 against 58.56 for matched rows (coding 1; 41.67 against 56.25 under coding 2; two-sided Mann-Whitney p 0.0085 and 0.025, post hoc), with mean C_P 4.77 against 5.42, and among them ρ(C_P, percentile) = +0.2634 (p 0.236; coding 2: +0.1836, p 0.402), opposite to the registered direction. Removing them moves the pooled coefficient by about 0.12 (coding 1) or 0.09 (coding 2) toward the registered direction. Because the removed brands are exactly those whose own products didn't come first, the reduced set isn't a random sample and gives no corrected estimate.

### Other departures found by the same audit and not recorded before

1. Method. The pre-registration names the method as "Automated browser-based extraction (Claude in Chrome)"; the data come from a Playwright script launched with `headless=False`, and the paper calls it a "Playwright headless browser".
2. Search names. `SEARCH_NAME_OVERRIDES`, present from the pre-acquisition commit c564926, changed the search string for Nogent (Goyon-Chazeau), Shibazi (Shi Ba Zi Zuo), CCK Chan Chi Kee and ZMF Headphones, against the protocol's rule that "The exact brand names used in search queries must match the registry entries verbatim to maintain traceability."
3. Completeness. The registries gave 26 (knives), 16 (kitchenware), 16 (headphones), 24 (skincare) and 24 (cosmetics) rows, so check 1 ("24 rows per substrate CSV") couldn't pass as written.
4. Date. The pre-registration says the acquisition date is recorded in DEVIATIONS; it wasn't. The rows are stamped May 28, 2026, 13:19:36 to 19:55:01 UTC.
5. Scorer. The scorer was re-authored in the data commit (blob bb05800f… at c564926 against 7dcb320d… at f89bb13); the published verdicts come from the later file.
6. Script version. The data commit f89bb13 (May 28, 2026, 17:26:42 EDT) holds the acquisition script locked before the collection (the c564926 version, SHA-256 b920793c8233effb0b34a66a32abd853f0d9cb8e6a9ad9c7065eb057d9d15217). The version whose product links the data carry (every listed row's `listing_url` is https://www.amazon.com/dp/{asin}), dd90956 ("ASIN-based result extraction + brand-name overrides", SHA-256 5b4fd0ea9f27d6705833dc8bde8d05d03dba02697a69d86ae7b41c1c58f6efbb, the copy deposited on OSF), was committed at 17:29:21 EDT, after the data commit and about an hour and a half after the last row's timestamp (15:55:01 EDT). So the script was changed after its pre-acquisition lock and committed after the data, as the scorer was. Both versions keep the lowest rank among the first three results.

7. Amendment. Entry 0 was committed at 18:26:47 EDT, 60 minutes after the data and the first scores (17:26:42 EDT), so the H_PV_Primary threshold went from 3 of 5 to 2 of 3 with the results known. No category met either version.
8. Prediction. The paper (section 1.4) says that no relation was expected. The registration predicts a negative correlation in all five categories (`PREDICTIONS`).
9. Dates. The paper (section 5) says that the recognition answers for headphones and skincare were "months" older than the ranks. They date from May 20 and May 22, 2026, 8 and 6 days earlier.

### What this entry changes

Nothing in the locked record. The labels stay as scored. The paper's next revision states what the script did, adds the values above as a post hoc section, and withdraws the conclusion that recognition is separate from sales. The program doesn't repeat this collection method (Amazon's conditions of use prohibit automated access to its pages). A corrected test is a new collection, registered first, from a licensed source, with a brand-to-product mapping fixed in advance; the note v26/CORRECTION_NOTE_2027-01-01.pdf lists what it needs.

### Records

The note v26/CORRECTION_NOTE_2027-01-01.pdf. The two codings and their scorer runs, deposited at v26/audit_2026-12-03/ (coding 1: classification.csv, SHA-256 9600bb99b032db80100a2e8e76541e5d2a4005f0c6f22dae7a6a1a4dfb8b111c; runs sens_summary.json, 11603fc6499db2e83c0a221f86d839f89ac08832b1045fe104bd6d65fd2a7075. Coding 2: a35_coding_rule.md, e31d15d00bb90855e8259447efde7144fffa7d87780e1911ef639ff0c85d4f99; a35_coding.csv, 360e5e95a21cae1a3f0ebb4849c43d5f0055a68a55f64338b2e900d6d6cf2871; a35_step1_hashes.txt, 05948df7eca89241e11278b2d7e6f95f493aefafde9cf88fd098898fac780346; runs scenarios_summary.json, 354342c27b859be95fec9f2be9458cf5254a0d2fca6a2afffb5662e467e7302f; comparison a35_vs_a26_r28.csv, 23c4f5d503789dfcb86a1b5291b7dcc2c4be2750f29528953d1f94f0ea7e5040), with a README that maps the file and column names to coding 1 and coding 2.
