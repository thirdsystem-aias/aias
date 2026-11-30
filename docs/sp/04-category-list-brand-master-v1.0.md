# Category list and brand master, version 1.0

*Finished draft for Pablo's review · Sun 29 Nov 2026 · branch `sp-drafts-v1` · nothing published*

Built from the draft on the local aias branch `sp7-category-brand-master` (commits 178fd99, 3ae5106 and 94c7bcf, Mon 23 Nov; files under `registries/master/`, with its README as the written rules). The work order is v1.2, section 7. No project doc holds this draft; the branch is the source, and it isn't on origin. This page is the written v1.0 text of the rules and the results. The data files stay on their branch, untouched.

**Gate.** None while internal. Brief 1 (numbers) before any part goes public. The coverage grid is the only part the work order plans as a public page.

**Marks.** `[OPEN n]` is a question still with Pablo, with its default in the review packet.

---

## What it is

The program has measured brands in many categories, and until now each study kept its own brand list. The category list gives every category one stable ID in a tree, and the brand master gives every brand one stable ID across every registry. Both are built from files already on disk, from public sources only, with no new collection.

| File (branch `sp7-category-brand-master`) | What it holds |
|---|---|
| `category_list_v1.0.json` | 52 nodes in a three-level tree: 7 sectors, 17 groups, 28 categories (20 measured, 8 registered in v0.44), plus the industries not yet covered |
| `brand_master_v1.0.json` | 678 brand IDs (`BR-00001` to `BR-00678`) from 887 registry entries in 37 source files, with each source's git blob and SHA-256 |
| `coverage_grid_v1.0.csv` | Categories by models: each cell lists the studies with answers on disk for that model |
| `build_master_v1_0.py`, `validate_master_v1_0.py` | Build the files from pinned git blobs (standard library only, no network) and check IDs, mapping, category references, conflict flags, and that no CIK or Wikidata ID was made up |

Rebuild from the repo root: `python3 registries/master/build_master_v1_0.py && python3 registries/master/validate_master_v1_0.py`.

## The 28 categories

| ID | Category | NAICS (2022) | Status |
|---|---|---|---|
| CAT-1001 | Facial skincare | 325620 | measured |
| CAT-1002 | Cosmetics (makeup) | 325620 | measured |
| CAT-1003 | Fragrance (niche and designer) | 325620 | measured |
| CAT-1004 | Kitchen knives | 332215 | measured |
| CAT-1005 | Premium cookware | code to confirm | measured |
| CAT-1006 | Home coffee roasters | 335210 | measured |
| CAT-1007 | Premium tea | 311920 | measured |
| CAT-1008 | Premium olive oil | code to confirm | measured |
| CAT-1009 | Premium spirits | 312140 | measured |
| CAT-1010 | Running shoes | 316210 | measured |
| CAT-1011 | Audiophile headphones | 334310 | measured |
| CAT-1012 | Passenger cars | 336110 | measured |
| CAT-1013 | Commercial coffee roasters | 333241 | measured |
| CAT-1014 | Household goods retail | code to confirm | measured |
| CAT-1015 | Project-management software | 513210 | measured |
| CAT-1016 | Personal finance apps | 513210 | measured |
| CAT-1017 | B2B software (SaaS) | 513210 | measured |
| CAT-1018 | Retail banks (US) | 522110 | measured |
| CAT-1019 | Airlines (US) | 481111 | measured |
| CAT-1020 | Technology brands | none (cross-industry) | measured |
| CAT-1021 | Car insurance (US) | 524126 | registered (v0.44) |
| CAT-1022 | Hotel chains (US) | 721110 | registered (v0.44) |
| CAT-1023 | Grocery store chains (US) | 445110 | registered (v0.44) |
| CAT-1024 | Fast-food chains (US) | 722513 | registered (v0.44) |
| CAT-1025 | Clothing and department stores (US) | spans two codes | registered (v0.44) |
| CAT-1026 | Pharmacies (US) | 456110 | registered (v0.44) |
| CAT-1027 | Convenience stores and gas stations (US) | spans two codes | registered (v0.44) |
| CAT-1028 | Fashion and luxury | spans manufacturing and retail | registered (v0.44) |

The eight v0.44 categories were registered and not yet collected when the files were built on Nov 23. v0.44 now has a verdict file (first committed Tue Nov 24, per the calls ledger), so they move to "measured" at the next rebuild `[OPEN 9]`.

---

## The rules

### Category IDs

- **C1.** `CAT-nnnn`, never reused. Level 1 uses 0001 to 0099, level 2 uses 0101 to 0999, and level 3 uses 1001 to 9999. A retired category keeps its ID and is marked retired.
- **C2.** Level 1 is the NAICS 2022 sector. Level 2 is the top level of Google's product taxonomy for goods, or a NAICS subsector for services. Level 3 is the category a study measures. GICS isn't used, because S&P and MSCI own it.
- **C3.** A code is printed only where it's certain. Otherwise the node says "code to confirm", gives the candidate official titles, and never a guessed number. Google IDs were checked on 2026-11-23 against Google's published taxonomy file (version 2021-09-21, SHA-256 30039729880ec5ac4851de088ad228a6898aa253f0de5d5ebea5bb1437478fce). NAICS codes were checked against the Census Bureau's 2022 code file (SHA-256 be12ba41002803359f49181c9bf33a03fbd08578f4f4a4c0bbad7aadaaea0316) and its 2022 Index File (SHA-256 6506b37b9546dd9cec1f8b79e0b38b68e547a5cce5fd6f8332d35024dbd6cd63).
- **C4.** Two studies measure the same category when their buyers choose among the same products. A difference in registry design (cells, tiers, "premium") is recorded on the node and gets no new ID. So v0.8 "premium kitchen knives" and v0.16 "kitchen knives" are one category, and so are v0.6 skincare and v0.20 skincare.

### Brand IDs

- **B1.** `BR-nnnnn`, never reused. Version 1.0 assigns IDs in source order, and every later version keeps every v1.0 ID, with new brands taking the next free number.
- **B2.** A renamed brand keeps its ID, and the old name goes into `former_names` with its date. In v1.0 this merged two pairs, BMO Harris into BMO and BB&T into Truist, because v0.40 codes them as renames and the successor is itself a registry unit. A renamed brand whose successor isn't a registry unit keeps its own ID with status `renamed`: Sovereign (now Santander Bank) and BBVA Compass.
- **B3.** A brand that merges or closes keeps its own ID with status `merged` or `closed` (Northwest, Pontiac, Quip). Phantom presence is a finding, so these brands are never folded into the buyer.
- **B4.** A field with nothing on disk is null. `status: null` means "not recorded in any registry", and nobody should read it as "active".

### Sub-brands

- **S1.** A sub-brand gets its own ID when models name it on its own `[OPEN 4]`. For v1.0 that's read from the registries: a name that any registry lists as its own unit gets an ID (Miyabi, Bob Kramer, Quicken Simplifi), and a name that appears only as an alias stays an alias ("Zwilling Miyabi" under Miyabi, "Kramer by Zwilling" under Bob Kramer).
- **S2.** A company's separately registered banners are separate IDs, for example Kroger and Kroger Pharmacy, or Walmart and Walmart Pharmacy. Linking them to a parent waits for parent IDs `[OPEN 5]`.
- **S3.** When the master is rebuilt, a sub-brand that later earns its own ID gets a new one, and its earlier mentions stay with the parent's ID.

### The same brand in several registries

- **D1.** Entries match on the normalised name: accents stripped, case folded, "&" read as "and", punctuation dropped.
- **D2.** Renames match as in B2.
- **D3.** Manual merges are written in the build. v0.8 "Henckels" (aliases Zwilling, J.A. Henckels) and v0.16 "Zwilling J.A. Henckels" are one unit.
- **D4.** Aliases never merge on their own, and some pairs are kept apart on purpose: Mercury the car marque and Mercury Insurance; YSL fragrance and Saint Laurent fashion, which have different owners; Citizens and First Citizens; the grocery and retail banners and their pharmacy brands.
- **D5.** One brand can sit in several categories, for example Chanel (fragrance, fashion), Rare Beauty (skincare, cosmetics), Aillio (home and commercial roasters) and Notion (project management, B2B). 23 IDs are in more than one category.

### Conflict of interest

- **K1.** `coi_employer: true` when the brand, an alias or a former name matches the employer-group list exactly. The list is copied as written from the latest screen on disk (`osf/v44/DEVIATIONS.md`, Entry 0), and it's ownership only. This page names no employer, as the independence statement requires.
- **K2.** One brand is flagged: BR-00303 Denon (v0.19 headphones). Denon came under Harman on 2025-09-23, and the record on disk says so in three places (v1.13 pre-registration section 11, `brand_domains_v1_13.csv`, the v0.44 list) `[OPEN 1]`.
- **K3.** Supply relationships aren't ownership and get no flag. They're recorded on the category nodes: tier-2 and tier-3 suppliers in v0.22 cars, and a biosimilars supplier in v0.44 pharmacies. Categories in which the employer competes (phones, TVs, appliances, telecom, streaming) aren't selected, and they sit under "not yet covered" with that reason.

### Where a category departs from the standard

- **Brands in place of establishments.** NAICS classifies establishments and Google classifies products, and the program measures brands. So car marques, spirits labels and retail banners sit under their makers' or sellers' codes.
- **Software.** Project management, personal finance and B2B SaaS sit under 513210, Software Publishers. Software sold as a service may belong under 518210. Finance apps are classified by what the app does, so they stay out of NAICS 52.
- **Narrower than the standard.** Running shoes have no node below Shoes, audiophile headphones are one segment of Headphones, and premium olive oil and premium tea are price-tier slices.
- **Wider than the standard.** One NAICS code (325620) covers skincare, cosmetics and fragrance, and the program splits them. Clothing and department stores, and convenience stores and gas stations, each span two NAICS industries. Fashion and luxury spans manufacturing and retail. Technology brands (v0.28) isn't an industry at all, so it sits under a "Cross-industry" sector.
- **Services.** Banks, airlines, insurance, hotels, restaurants and the retail categories have no Google product node, so NAICS alone classifies them.
- **Not yet covered.** The 14 NAICS sectors with no category, the 36 subsectors not covered inside the 6 covered sectors, and the v0.44 notes on why some weren't chosen (conflict of interest, no public ranking, or households can't choose, as with utilities). Pablo's Nov 9 rule is as many industries as possible, so this list feeds study selection.

### Coverage grid

- 18 model IDs as columns. Dated snapshots fold into the base ID, so `gpt-4o-2024-08-06` becomes `gpt-4o`.
- Each cell lists the studies with answer text on disk for that model in that category. v0.34 and v0.41 are the t2 and t3 waves of the omnibus.
- Left out: the v0.5 archive (its category is unclear in the scan) and the TCL sandbox, which is no program study.
- Missing from the grid: studies that collected after the Nov 10 scan, other than v0.40 and v0.42, among them v0.45, v0.62, v0.63 and the v1.x method studies, which re-analyse existing answers.

### What's on disk and what isn't

- **CIKs.** 12 SaaS companies, from the Shift B2B revenue notes.
- **Wikidata.** 77 Q-IDs on disk. 60 are set as `wikidata_id` because the cited label is the brand itself, and the other 17 cite a company or product line, so they stay in `wikidata_on_disk`.
- **Tickers and exchanges.** None on disk, so all are null `[OPEN 7]`.
- **Status.** 564 IDs have none recorded `[OPEN 6]`.
- **Parents.** 59 brands have a parent on disk, and parents aren't IDs yet `[OPEN 5]`.

---

## Open questions (defaults in the review packet)

1. Denon (K2). The draft asked whether the brief's note "Denon is NOT Harman" should be corrected.
2. Codes to confirm. The Google ID for home coffee roasters (no node in the 2021-09-21 file), and NAICS for olive oil (311224 or 311225), cookware (332215, 331511, 327212, 327215 or 327110) and household goods retail (449129, 455110 or 455211).
3. Studies per brand are listed per registry, so a brand shows in every study that reused its registry. 32 IDs are `alternate_only`.
4. Sub-brand rule S1 needs a mention-count test and a floor once Paper B's mention tables exist.
5. Parent companies as IDs of their own.
6. A status sweep for the 564 IDs with none recorded would be new collection.
7. More tickers, exchanges and CIKs from the Shift lookups, which exist only as project docs.
8. The premium tea registry is a git symlink to an absolute path and breaks in any other clone.
9. Rebuild after v0.44 is scored. IDs don't change.
10. The branch isn't on origin and sits on the old `v0.40` base, so its diff against `main` shows 746 files. Only the three commits under `registries/master/` belong to this work.

## Revision notes

- Draft · 23 Nov 2026 · `registries/master/README.md` on `sp7-category-brand-master` (94c7bcf).
- v1.0 candidate · 29 Nov 2026 · the README's rules and results written out as one page in plain words; the category table added from `category_list_v1.0.json`; the v0.44 status note and the branch note (open questions 9 and 10) added; no rule, ID or count changed.
