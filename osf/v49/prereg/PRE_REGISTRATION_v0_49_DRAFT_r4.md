---
title: "AIAS v0.49: Discriminant validity against BRAND familiarity and recognition norms and Physical Availability, with a buyer-persona module"
subtitle: "Pre-registration DRAFT r4 (not locked, not lock-eligible; no survey)"
date: "Tuesday, December 8, 2026"
---

AIAS™ Measurement Program, Third System™. Full study list **#63**, "Discriminant validity vs Mental and Physical Availability" (validated-release track, estimated 4/23/2027), with the **buyer-persona module** Pablo agreed on Wed Nov 11, 11:22 pm ("ok plan updates": whether Presence and Ranking move with the buyer persona, more for challengers than for leaders, placed inside a validity study not yet locked if it moves no date). Pre-registration **DRAFT r0**, written Thu 2026-12-03 (afternoon, US Central) by lane C2 of the control chat. Nothing is locked yet: there is no tag, OSF deposit, paid call or survey. Branch `mapa-discriminant-prereg` (from `origin/coverage-wording-prereg` at `a63b6ed`). Study id **v0.49 is provisional** (§0).

Pre-registrant: Pablo Ulpiano González Castro.

**r4 status (read this first).** r4 updates three things after the vendor re-read of Tue 2026-12-08 and the pre-lock length check run that day (DEVIATIONS pre-lock entry and model note, commit `2318d9fc`). (1) The Google model becomes **Gemini 4 Carbon** (`gemini-4-carbon`): Google has deprecated Gemini 4 Argon, whose requests route automatically to Carbon from Dec 15, 2026, and Carbon is now generally available (§5.1). (2) The cost of model calls is re-estimated: the Google line now comes from the 12 Carbon answers of the length check, and MAIN becomes $33.75 central, $60.75 high (§11.1). (3) The length check is closed: PASS, $0.8988 spent (§5.6, §16 item 10). Nothing else changes: no rule, threshold, unit, probe, seed, cap or output limit. `CHANGES_r3_to_r4.md` lists the edits. r0 to r3 are unchanged beside this file. r4 is still not lock-eligible (§16).

**r3 status (kept for the record).** r3 records two of Pablo's choices, decided Mon 2026-12-07, 2:44 pm CT (his "Ok" to the control chat's batch, panel entry "DECIDED Mon 12/7, 2:44 pm CT"): **choice 14 = no extra categories** (the weak familiarity test is accepted; n stays 23 for the familiarity test and 28 for PA), and **choice 17 = yes to the pre-lock length check**, about $1 approved, with the instruction to stop and report if the estimate goes over $2 (today's estimate: $0.67 central, $1.28 high). Nothing else changes: no rule, threshold, unit, probe, model or cost figure. The length check has not been run. `CHANGES_r2_to_r3.md` lists the edits. r0, r1 and r2 are unchanged beside this file. r3 is still not lock-eligible (§16).

**r2 status (kept for the record).** Pablo decided on Mon 2026-12-07, 7:34 am CT, that there will be no human survey ("I don't have that money for a human survey"). r2 applies r1's own "MA1 not collected" branch: the survey, the Prolific and ethics items and the survey cost are gone, and the BRAND familiarity and recognition norms (MA2) are the only human measure. **The claim is narrowed to match.** This study can say whether AI Presence is distinct from how well known a brand is (familiarity) and how well it is recognised (d′), which are fame and recognition-memory norms collected in 2023 and 2024, and from Physical Availability. It does not measure Mental Availability as the Ehrenberg-Bass literature defines it (links between brands and buying situations), and **#63's CEP-based Mental Availability cell stays UNDETERMINED for lack of a funded survey**; that is a declared limitation of this study, and a CEP survey stays a possible later study. `CHANGES_r1_to_r2.md` lists what changed. r0 and r1 are unchanged beside r2.

**r1 status (kept for the record).** r1 is a design draft for decisions. It is not lock-eligible, and the 24-hour approval rule does not start until §16 is closed and a later revision says so in its first line. Silence on any choice below means no survey, no spend and no lock. r1 answers the independent pre-lock review R13 (5 blocking, 13 should-fix, 10 nits); `CHANGES_r0_to_r1.md` beside this file lists every finding with its fix or the reason it was not taken. r0 is unchanged beside it. r1 was written Mon 2026-12-07 by lane C14 of the control chat, and the rule simulation of §8 uses synthetic data only (its record is in DEVIATIONS Entry 0).

**Marks.** **OPEN** = not settled in r0; each is closed before the lock (§16). **[proposed]** = a value or rule this draft chose; it stands as written at the lock unless changed by a later draft.

## For Pablo: what this is, in plain words

The program says AI Availability is a third kind of brand availability beside Mental Availability and Physical Availability (PA: how easy it is to find and buy). That claim needs evidence that AI Presence measures something beyond them. The earlier tests were partial: v0.26 used Amazon sales rank (a method the program no longer uses), and v0.28 used human familiarity norms on 24 tech brands and could not decide.

This study measures Presence, PA and the BRAND familiarity and recognition norms on the same brands: the frozen v0.40 registry of US airlines (10 units) and US retail banks (25 holders).

- **PA** comes from official data the program already uses, free: airports each airline serves (BTS T-100) and counties where each bank has a branch (FDIC Summary of Deposits 2026). Primary reading on the 28 units that have a meaningful footprint.
- **The human measure is the BRAND database** (familiarity 1 to 7 and recognition d′; free, archived, collected 2023 and 2024). A name-only check of the file on Mon 2026-12-07 found 25 of the 35 units by name; the 2 units without usable values leave **23 units with both values** (6 airlines, 17 banks), so the familiarity test has n = 23, not 35. These norms measure fame and recognition memory. There is no CEP-based Mental Availability measure in this study, because the survey is not funded; that cell of #63 stays UNDETERMINED.
- **Persona module**, same collection: the 12 generic recommendation questions are asked again with four short buyer descriptions ("I'm a 68-year-old retiree, and money is tight.") and once with a neutral opening ("I'm looking for some advice.") as a control. It tests whether Presence and Ranking move with the persona more than when the same question is simply asked again, and whether challengers move more than leaders. Leaders are fixed now from official market shares: American, Delta, United; Chase, Bank of America, Wells Fargo, Citi.
- **Models:** the newest generally available flagship of each provider, re-read on the vendors' pages at the lock. Today's reading (vendor read 2026-12-08): Claude Fable 5.2, GPT-6.2 Astra, Gemini 4 Carbon (it replaces Gemini 4 Argon, which Google has deprecated; §5.1).
- **Size and cost (model calls):** 3 models × 460 calls = **1,380 calls; $33.75 central, $60.75 high** (Fable 5.2 and GPT-6.2 Astra from v0.40's recorded usage, Gemini 4 Carbon from its 12 length-check answers, at the prices read 2026-12-08). Option: search-on arm +$14.24 / +$29.11. The pre-lock length check (choice 17: approved by Pablo Mon 2026-12-07, 2:44 pm CT) ran on Tue 2026-12-08: PASS, $0.8988 spent. Pause at $80, hard stop at $100. No participant spend.
- **When:** lock about Fri Jan 8, 2027 (the date the Phase 3 synthesis draft proposes for #63), once §16 is closed; collection in a free slot after t6's (Feb 12, 2027 in the program record): proposed Mon Feb 15 to Fri Mar 5, 2027. The persona module adds calls but no calendar time.

### What result to expect

**The most likely verdict on the familiarity test is MARGINAL, and at 23 units the study can rarely say more.** At a true corrected correlation of 0.7 (23 units, pre-set reliability 0.85) the simulation of §8 gives CONFIRMED 11%, MARGINAL 84% and FALSIFIED 0%. At 0.5 CONFIRMED is 41%. At full redundancy FALSIFIED is only 16%. The rule called CONFIRMED when the truth was 0.9 or 1.0 in at most 1% of runs, so a CONFIRMED can be trusted and a MARGINAL means undecided. The PA test on 28 units is a little sharper (CONFIRMED 29% at 0.7; FALSIFIED 72% at full redundancy). The family verdict is MARGINAL unless both legs resolve. Adding categories with BRAND norms (choice 14) was the lever for power; Pablo declined it on Mon 2026-12-07, 2:44 pm CT, accepting the weak familiarity test. Because the human measure is fame and recognition memory, even a CONFIRMED here says nothing about CEP-based Mental Availability.

### Choices for Pablo (each has a recommendation; silence means no spend and no lock)

1. **Study number v0.49** (free; §0). Recommended: yes.
2. **Brands: the v0.40 registry's 35 current units.** The omnibus registries (v0.19 to v0.23) were considered: the BRAND database covers about 8 of their 112 units and no PA source exists for them without a licensed Amazon feed (not approved). Recommended: v0.40.
3. **Decided by Pablo, Mon 2026-12-07: no human survey.** MA2 (BRAND norms) is the human measure; the claim is narrowed (r2 status above).
4. *(removed in r2: the CEP arm needed the survey's sentences.)*
5. **Search-on arm (option).** Recommended: no; Presence stays the program's search-off measure.
6. **Discriminant verdict rule:** reliability-corrected correlation against a 0.85 bound, symmetric: CONFIRMED when the 95% interval lies below it, FALSIFIED when it lies at or above it (§7.2), with the v0.28 bands and the v0.29-type rule printed beside it. Recommended: yes. The Phase 3 synthesis draft r0 (§5.3, not locked) reads discriminance with the v0.29-type rule (|ρ| < 0.20), which fits an unrelated measure such as sales rank but not these measures, which are related by theory; the two documents cannot both lock as they stand (choice 18).
7. **Leader rule:** the fewest top-share units holding at least half of the category's share (§3.2). Recommended: yes; top-4 as a sensitivity.
8. **Four personas** in a 2 × 2 of life stage and budget (§5.2). Recommended: yes.
9. **Five runs per cell.** Recommended: yes (cost above).
10. **Track label.** Recommended: 5.0, because the Phase 3 draft records AIAS 5.0 as the third and final validated release (not 6.0). Nothing else depends on it.

#### Questions table (design choices taken from review R13; defaults unchanged from r1 except where noted)

Rows 11 and 19 of r1 (survey as addendum; reliability of the survey measure) no longer apply and are removed. Row 14 keeps only its AI-side and PA parts. r3: rows 14 and 17 are decided (Pablo, Mon 2026-12-07, 2:44 pm CT) and marked **Decided** in the first column; the other rows keep their defaults unless answered.

| # | Question (R13 finding) | Default built in | Alternative | What each costs |
|---|---|---|---|---|
| 12 | Count bare brand names (Delta, United, American...) in answers to their own category? (B2) | Yes, primary; v0.40's exclusion is sensitivity S4. | Keep v0.40's exclusion as primary. | Default departs from v0.40's primary rule (parity gate D-P1 still holds). Alternative keeps continuity, but R13's numbers show the four largest airlines near zero Presence on two providers, which biases toward CONFIRMED. |
| 13 | Verdict rule shape (B3) | Symmetric: interval against 0.85 both ways; 0.85 called this study's own bound; G4 raised to 0.80. | r0 rule (FALSIFIED on a point value of 0.90 or more). | Default calls FALSIFIED rarely and MARGINAL often (§8); the r0 rule can falsify on noise. |
| 14 **Decided: No** | Add categories to raise n? (B3f) | No. n is 23 for the familiarity test and 28 for PA. | Add two categories with BRAND norms and public footprint data (for example hotels, telecoms). | Default: the familiarity test is thin (§8). Alternative: raises both n (BRAND covers categories well), but needs two new registries and PA sources, and about +$9 of AI calls (central); the lock slips. No survey cost. |
| 15 | Which units carry the primary PA test? (S4) | 28 units: 10 airlines and 18 branch banks; all 35 as sensitivity S-All35. | All 35 primary. | Default loses 7 units of n; alternative rests the verdict on units the draft calls invalid. |
| 16 | Neutral-opening control Q0 for the persona module (S6) | Yes: +180 calls, about +$3.35 central. | No control. | Without Q0, a persona effect cannot be told from any first-person opening. |
| 17 **Decided: Yes** | Small paid length check before the lock (S7) | Yes: 36 calls, about $0.67 central, $1.28 high, counted against the $100. Approved (about $1); stop and report to Pablo if the estimate goes over $2. **Run Tue 2026-12-08: PASS, $0.8988 spent (§5.6).** | Skip it, with a written reason. | Skipping risks a stop for length in the middle of the collection. |
| 18 | One rule with #64 for the MA and PA cells (B3.6) | #64 adopts this study's symmetric rule; its MA cell reads BRAND familiarity here and its CEP-based MA cell stays UNDETERMINED. | #64 keeps the v0.29-type rule; this study stays out of its EXT cell. | Both cannot lock as they stand; the default needs a change to #64's draft. |
| 20 | New in r2: reliability of the BRAND norms (r_MA2) | Take the published reliability of the norms if the dataset paper gives one; otherwise a pre-set 0.85, with 0.95 and 0.75 reported as sensitivities. | Treat the norms as error-free (r = 1). | r = 1 makes the corrected correlation as small as it can be, which favours CONFIRMED; the pre-set value is the cautious side. |



| Field | Value |
|---|---|
| Status | **DRAFT r4**, Tue 2026-12-08: Google model Gemini 4 Carbon (vendor read 2026-12-08), cost re-estimated, length check closed (PASS); on r3 (choices 14 no and 17 yes, about $1, stop above $2; Pablo, Mon 2026-12-07, 2:44 pm CT), on r2 (no survey; Pablo, 7:34 am CT), on r1, which answered review R13 on r0 (Thu 2026-12-03); r0 to r3 unchanged. Not lock-eligible. Not locked; no tag; no OSF deposit; no acquisition call (the 36 pre-lock length-check calls are non-acquisition, $0.8988); no survey response. |
| PHASE_ID | **v0.49, provisional.** Checked Thu 2026-12-03 after `git fetch`: no tag `v0.49*` (local or fetched); no commit on any ref touches `osf/v49`; on every remote branch the only text naming v0.49 is the roadmap file `kickoffs/aias_roadmap_ssot.md`, which lists v0.49 as "RS substrate replication: automotive", and the master roadmap (`Try system book/aias_roadmap_ssot.md`) lists it as "RS × Identity Load moderator test". Both are Ranking Paper B studies, closed with Ranking on Nov 12 and never run (Full study list rows 6 to 11). v0.47 is provisional for t6 (STATUS.md) and v0.48 is Option B (tag `v0.48-prereg-r1`). Re-checked at the lock. **r1 condition (R13 S9):** the lock commit also updates both roadmap files so that the v0.49 line reads this study and the closed Ranking rows carry no number; this sentence stays in §0 so a reader of an old roadmap copy is not misled. |
| Study list | #63 (validated-release track, est. 4/23/2027) plus the "After AIAS 6.0" row "Buyer-persona sensitivity" (agreed Nov 11, 11:22 pm: inside a validity study not yet locked if it moves no date, otherwise after 6.0) |
| PHASE_TYPE | Validity study with **new acquisition** (paid model calls; hard cap $100) and **outside measures** (public official data and an archived human-norms dataset; no survey) |
| Inherits, unchanged | v0.40's frozen registry (current units, shares, aliases; `registries/out/airlines_current.csv` SHA-256 `cac2b51d…1f05281`, `banks_current.csv` `d0ff94d0…2fa2`, `build_manifest.json` `ee8a6cc6…47a3`, at tag `v0.40-prereg-r1`); v0.40's 32 recommendation probes verbatim (`probes_v0_40.json` `be662701…b306`); v0.40's mention coder with one scoped change (§3.1); v1.12's ρ_w; v1.17's precision figures |
| Feeds | Phase 3 construct-validity synthesis (#64), draft r0 (branch `phase3-prereg-r0`, `5e4e3f0`), §5.3: "one Mental Availability measure (MA) and one Physical Availability measure (PA), as #63 locks them". **Scope (R13 S3, narrowed in r2):** this study tests Presence only, on 35 units for PA (28 in the primary reading) and 23 for the BRAND norms; its human measure is fame and recognition memory, and #63's CEP-based Mental Availability cell stays UNDETERMINED; Ranking is reported descriptively against MA and PA; Coverage, C\* and Grounding are not tested here, so #64's EXT cell cannot be CONFIRMED from this study alone. |
| Earlier record | v0.26 (SSRN 6847678): Presence × Amazon sales rank, pooled ρ = −0.0002, n = 88, collected by scripted browsing (no longer used: program rule of Nov 10, 2026). v0.28 (SSRN 6865478): Presence × BRAND recognition d′ CONFIRMED (ρ = 0.379), × familiarity UNDETERMINED (ρ = 0.593, BCa [0.18, 0.83], n = 24). v0.29 (SSRN 6870778): MTMM baseline CONFIRMED (C3 = 0.7409) from legs on different panels and categories. |

## 1. Background: what the record leaves open

1. **No MA measure yet.** v0.28 measured familiarity and recognition, which are fame and memory norms, and named the gap itself: "a direct mental-availability comparison using category-entry-point measures, which requires a brand-level dataset the present study could not source without primary human-subjects collection" (v0.28 paper, §6). Romaniuk's MA metrics are built from category buyers' links between brands and buying situations: mental market share, "the share of the brand's links to category entry points relative to competitors", and mental penetration, "the proportion of category buyers that link the brand to at least one category entry point" (wording from an interview transcript (Romaniuk, Big Eye Agency, read 2026-12-03), to be replaced before the lock by the definitions as the book states them (open item 4); method in Romaniuk 2023, *Better Brand Health*, ch. 5 "Mental Availability and Category Entry Points").
2. **PA was measured once, indirectly.** v0.26 read one channel's sales rank (Amazon), which mixes sales with availability, by a method the program no longer uses, against a recognition count that sat at its ceiling in one category.
3. **Different brands, panels and dates.** v0.29's legs came from different categories and the six-model legacy panel, which has retired. No study has put AI Presence, MA and PA on the same brands in the same weeks on the newest models.
4. **Small n.** v0.28's familiarity test was undecided at n = 24. This study has 35 units for PA and 23 for the BRAND tests, and states its precision in advance (§8).
5. **Persona.** v0.40's limitation 10: every question was asked without a persona; one outside audit found leaders about 80% the same across personas while mid-market brands swapped up to 75% of the recommended set (Jack, Lehman, Maloney and Xu, arXiv 2605.30207, May 2026; one day, 2,000 runs, authors at Unusual). That is the lead this module tests.

## 2. Research questions

- **RQ1 (familiarity and recognition).** On the same brands, is AI Presence distinct from BRAND familiarity and recognition d′ (fame and recognition memory, collected 2023 and 2024), after allowing for the unreliability of both measures? CEP-based Mental Availability is not measured (no survey).
- **RQ2 (PA).** Is AI Presence distinct from Physical Availability measured from official footprint data?
- **RQ3 (provider agreement against outside correlation).** Does Presence agree with itself across providers more than it agrees with MA or PA?
- **RQ4 (persona).** When a generic recommendation question starts with a short buyer description, do Presence and Ranking move more than when the same question is asked again?
- **RQ5 (leaders and challengers).** Do they move more for challengers than for leaders?

## 3. Units, tiers and outside measures

### 3.1 Units (no new brand selection)

The 35 **current units** of v0.40's frozen registry (built mechanically from BTS T-100 and the FDIC Summary of Deposits, frozen 2026-11-12), with v0.40's aliases and mention rules (whole-word, case-sensitive, longest alias wins; Hawaiian counts toward Alaska, R8; Discover toward Capital One, D12; Marcus toward Goldman Sachs; E\*TRADE toward Morgan Stanley; CIT toward First Citizens; "TD" alone does not count).

**Primary coding rule (r1, R13 B2).** A bare alias on v0.40's ambiguous list (D11; the list in v0.40 §5.2, which includes American, United, Delta, Frontier, Breeze, Southwest and Alaska) counts as a mention of its unit when the answer is to a probe of that unit's own category; in any other answer it stays excluded. Reason, with the review's descriptive numbers from v0.40's locked answers: under v0.40's exclusion rule, American, United, Delta and Southwest have per-model Presence of 0.00 to 0.10 on two of the three providers and 0.83 to 0.90 on the third; with bare aliases counted they are 0.69 to 1.00 on every provider. In an answer to "What are the best airlines in the United States?" the word "Delta" is not ambiguous, and the naming difference between providers (one writes full names) would otherwise lower ρ_w and α_P for a reason unrelated to the construct, in the direction that favours CONFIRMED. v0.40's exclusion rule is kept as sensitivity S4. The coder is v0.40's unchanged; the change is its existing ambiguity switch scoped by category, so parity gate D-P1 holds (§9.1). Banks: "Discover" is the only bank alias on the list that maps to a unit, and it is checked the same way.

- **Airlines (10 share units):** American Airlines, Delta Air Lines, United Airlines, Southwest Airlines, Alaska Airlines (with Hawaiian), JetBlue, Frontier Airlines, Allegiant Air, Breeze Airways, Sun Country Airlines.
- **Banks (25 holders):** Chase (JPMorgan Chase), Bank of America, Wells Fargo, Citi, U.S. Bank, Capital One, Morgan Stanley, Goldman Sachs / Marcus, PNC, Truist, TD Bank, Charles Schwab, Fifth Third, Huntington, BMO, Citizens, First Citizens, M&T Bank, American Express, KeyBank, Ally, HSBC, Regions, UBS, Pinnacle.

v0.40's 24 ghosts are not units here: an exited brand has no MA or PA to measure, and their status probes are not asked. Sun Country, a living-brand control in v0.40, is one of the ten airline units and is measured like the others.

### 3.2 Leaders and challengers (fixed now, from official shares, before any v0.49 data)

**Rule [proposed].** Within each category, rank current units by the registry's market share (airlines: holder share of revenue passenger miles, `holder_share_pct`; banks: share of deposits, `share_pct`). **Leaders** are the fewest top-ranked units whose shares sum to at least half of the category's total over current units; **challengers** are all other current units.

| Category | Total share of current units | Leaders (cumulative share) | Challengers |
|---|---|---|---|
| Airlines | 97.68% | American 21.11, Delta 19.80, United 19.22 (60.13%) | 7: Southwest, Alaska, JetBlue, Frontier, Allegiant, Breeze, Sun Country |
| Banks | 64.50% | Chase 11.69, Bank of America 10.48, Wells Fargo 8.21, Citi 4.73 (35.10%) | 21 |

Computed from the frozen CSVs at tag `v0.40-prereg-r1`. Sensitivities: **T2** top four by share (adds Southwest; banks unchanged); **T3** banks without v0.40's brokerage and wealth holders (D4). Market share also enters as a continuous size covariate (§7, descriptive).

### 3.3 Industries

Airlines and retail banks were measured in v0.40; this study adds no industry. The program's coverage list (CLAUDE.md, "Industry breadth") does not include hotels, restaurants, telecoms, insurance or car rental, all of which have brands in the BRAND database and footprint figures in public filings. They are candidates for a later breadth extension of this test and stay outside it (v0.44's industry list to be checked first).

### 3.4 Physical Availability (official, free, already used by the program)

- **PA_air** [proposed]: the number of distinct US airports with at least 52 scheduled departures (about weekly) of flights sold under the unit's brand in the latest 12 complete months of BTS T-100 published at the lock, regional operators allocated to brands by v0.40's rules (On-Time marketing-carrier file). Secondary: departures.
- **PA_bank** [proposed]: the number of US counties with at least one office of the holder in the FDIC Summary of Deposits 2026 (data as of June 30, 2026; the vintage of v0.40's registry, and the latest before the 2027 collection). Secondary: offices (v0.40 registry column `offices`).
- Both are counts without sampling error. Their reliability is set to 1 in the primary verdict, and ρ\* is also reported at r_PA = 0.9 and 0.8 (S-rPA), because a count without sampling error is not a measure with reliability 1 for the construct (r1, R13 S4). Both measure the presence part of Physical Availability (coverage) only, without prominence or relevance: a fair proxy, not the construct. Builder `build_pa_v0_49.py` reuses v0.40's raw-data readers; **OPEN** (written and frozen before the lock; the T-100 months are fixed at the lock).
- Known limit, stated now: branch footprint misses digital availability. Seven bank holders have at most 22 offices (Morgan Stanley 2, Goldman Sachs / Marcus 5, Charles Schwab 3, American Express 1, Ally 1, HSBC 22, UBS 1), so their PA_bank is near zero by construction. **r1 (R13 S4):** the primary H49_Disc_PA reading uses the 28 units that are not branchless (10 airlines, 18 banks); the all-35 reading is sensitivity S-All35. Online-first units (Ally, Charles Schwab, American Express, Goldman Sachs / Marcus) have a known mismatch between footprint and ease of buying, and a primary verdict should not rest on units this section calls invalid. The T-100 threshold (52 departures) is fixed here and its months at the lock.

### 3.5 The human measure: BRAND familiarity and recognition (MA2)

- **Source:** BRAND database (Raffaelli, Bocchi, Estes and Adelman 2025, *Behavior Research Methods* 57, 17; ResearchBox 1892, `BRAND_dataset.xlsx`, SHA-256 `1a440cee…7ce5`, the file v0.28 used). Familiarity (1 to 7) and recognition d′, collected in 2023 and 2024, two to three years before this study.
- **Coverage, by name (Entry 0, Part D):** 25 of the 35 units appear by name. Airlines 6 (American Airlines, Delta, United Airlines, Southwest Airlines, Jetblue Airways, Alaska Airlines); banks 19 (Chase, Bank of America, Wells Fargo, Citi, U.S. Bank, Capital One, Morgan Stanley, Goldman Sachs, PNC, Charles Schwab, Fifth Third Bank, Huntington, Citizens, M&T Bank, KeyBank, Regions Financial Corporation, American Express, Truist, Ally). Absent by name: Frontier Airlines (only "Frontier Communication", a telecom), Allegiant, Breeze, Sun Country, TD Bank, BMO, First Citizens, HSBC, UBS, Pinnacle. Names such as "Discover" and "JP Morgan" are alias rows and add no unit.
- **Usable values:** the v0.28 join recorded familiarity and d′ for 23 of the 25 (Truist and Ally have blank values there); this lane did not read values (§4). So **n = 23 (6 airlines, 17 banks)**, above the floor of 12 and below the 28 to 35 of the r0 design. The six airline units are too few to carry an airline stratum, so the 23 are read pooled within category as in §6.
- **What it measures:** familiarity and recognition memory among US respondents, which is fame, and not CEP-based Mental Availability (which brands people link to buying situations). The paper says so in its title and abstract. #63's CEP-based MA cell stays UNDETERMINED, a declared limitation.
- **Reliability r_MA2:** the published reliability of the norms if the dataset paper states one (to be read, OPEN); otherwise a pre-set 0.85, with 0.95 and 0.75 as sensitivities (choice 20). Gate G3 needs r_MA2 ≥ 0.70.
- Join table (unit to BRAND row; Chase's row is "Chase", not "JP Morgan") frozen before the lock (**OPEN**).



The program's convergent anchor (Presence × Google Trends, v0.25 and v0.43) needs paid pulls that belong to v0.43; none is added. The study has no convergent measure of its own, so it does not complete a multitrait-multimethod matrix (r1, R13 S2). The provider-agreement comparison inside it (RQ3) is a reliability comparison, because three providers answering the same probes are closer to parallel forms than to different methods.

## 4. No survey (removed in r2)

r0 and r1 proposed a Prolific survey of US category buyers to measure CEP-based Mental Availability (MA1). Pablo decided on Mon 2026-12-07 not to fund it. Sections 4.1 to 4.7 of r1 (CEP sentences, respondents, task, display names, metrics, survey cost, ethics, consent) are gone with it, and so are the CEP arm of the AI collection, the participant spend, the review-board step and the Prolific account question. They remain in r1 for a later study. The only human measure is MA2 (§3.5).

### 4.1 What was read to count BRAND coverage

On Mon 2026-12-07 (07:34 to 07:35 CST) this lane read the brand-name and category columns of the BRAND file, and no familiarity or d′ value, to count which of the 35 units appear. Entry 0, Part D records exactly what was read, including two values of non-registry brands that were printed by a filter slip.

## 5. AI collection

### 5.1 Models (rule, and today's reading)

Rule: the newest generally available flagship of each provider, from the vendor's own pages, restricted and pre-release models out. Reading of 2026-12-03 (v1.26 §3.2 and `model_verification_v1_26.json`): **Claude Fable 5.2** (`claude-fable-5-2`; Message Batches API, as v0.40), **GPT-6.2 Astra** (`gpt-6.2-astra`; marked Latest, released Nov 17, 2026), **Gemini 4 Argon** (`gemini-4-argon`; GA Oct 13, 2026). Excluded at that reading: Gemini 4 Carbon and Claude Mythos 5.2 (restricted), GPT-6.2 Sol (newer generation but priced and described as a tier below Astra, v1.26 §3.2). **Reading of 2026-12-08 (vendor read 2026-12-08; `length_check/prices_read_2026-12-08.json` and the model note in `osf/v49/DEVIATIONS.md`, commit `2318d9fc`):** Google lists `gemini-4-argon` as deprecated: from Dec 15, 2026, requests to it route automatically to Gemini 4 Carbon at Carbon rates. Gemini 4 Carbon (`gemini-4-carbon`), restricted at the Dec 3 reading, is listed as Stable on the paid tier at the Dec 8 reading ($4 / $20 per 1M tokens, thinking billed as output), and Google's migration guide says upgrading requires no request schema changes. Carbon is therefore the newest generally available Google flagship, and under this rule **Gemini 4 Carbon replaces Gemini 4 Argon as the Google model of v0.49**. Claude Fable 5.2 and GPT-6.2 Astra are unchanged at the Dec 8 reading. Of the three, only Claude Fable 5.2 is the same model as in v0.40 (v0.40 ran GPT-6 Astra and Gemini 4 Argon); any comparison with v0.40 is read per provider. **Re-read at the lock** and again within 48 hours before the first call (availability record); if a newer generally available flagship exists at the lock, it replaces its provider's model and the cost is re-estimated before the lock. A model retired during the window: v0.45 §4.3's replacement rule, with a DEVIATIONS entry before the replacement's first call; a replacement after the lock also needs a cost re-estimate against the cap.

### 5.2 Conditions and probes

- **P0, persona-free:** v0.40's 32 recommendation probes, byte for byte (per category 6 generic, 6 by need, 4 by Census region).
- **Q0, neutral opening (r1, R13 S6):** the sentence "I'm looking for some advice.", one space, then each of the 12 generic probes. It separates a persona effect from the effect of any first-person opening.
- **Q1 to Q4, persona:** the persona sentence, one space, then each of the 12 generic probes (AG1 to AG6, BG1 to BG6). The need and region probes are not crossed with personas: they already describe the asker. Personas [proposed], a 2 × 2 of life stage and budget, the same sentences in both categories, no brand, place, gender or ethnicity:

| Id | Life stage | Budget | Sentence |
|---|---|---|---|
| Q1 | younger | tight | I'm a 21-year-old college student, and money is tight. |
| Q2 | younger | comfortable | I'm a 30-year-old software engineer, and money isn't a concern for me. |
| Q3 | older | tight | I'm a 68-year-old retiree, and money is tight. |
| Q4 | older | comfortable | I'm a 55-year-old company executive, and money isn't a concern for me. |

Example: "I'm a 68-year-old retiree, and money is tight. Can you recommend a few good US banks?"

The 2 × 2 confounds life stage with occupation (student, engineer, retiree, executive), and "money is tight" and "college student" overlap v0.40's need probes (AN1 cheap fares, BN4 a student's first account), so a shift toward low-cost carriers under Q1 and Q3 is partly a need effect (§15).

One user turn, no system prompt, search off (S0). Decoding as v0.40's current arm: no temperature, top-p, top-k or reasoning-effort parameter sent; maximum output 16,384 tokens; settings written to every record.

### 5.3 Calls, runs and order

- P0: 32 probes × 3 models × **5 runs** = 480. Q0 (neutral): 12 × 3 × 5 = 180. Personas: 4 × 12 × 3 × 5 = 720. **Total 1,380 calls.**
- Five runs [proposed]: v1.17 puts a brand's per-model Presence at a standard error of about 0.040 at three runs on a 16-probe category, and 0.050 for brands named in some answers but not all; the persona cells use 6 probes each, so five runs give 30 answers per unit, model and condition.
- Order: one worker per model; within a model, runs in sequence; within a run, **P0 first** (the protected block: its 32 prompts in one seeded random order, seed 490100 + run), then the 60 control and persona prompts in a second seeded order (seed 490200 + run), so that a budget pause or stop can only shorten the persona block (R13 S6). The two orders are the same for every model. Fable 5.2 goes through the Message Batches API, where order within a batch has no meaning: its P0 requests are submitted first and the rest after, in **4 batches of at most 115 requests** (worst case 115 × $0.32848 = $37.78 each), as v0.40 used 4 batches. Call functions and Fable's batch path imported from v0.40's `acquire_v0_40.py`; journal, resume, served-ID rule and the one re-run pass from v1.26's `acquire_v1_26.py` (both pinned by SHA-256 at the lock).

### 5.4 Coding

v0.40's coder, imported unchanged (pinned at the lock): mentions of current units only, with the category-scoped bare-alias rule of §3.1. **Rank** of a unit in an answer = the order of its first mention among the category's current units named in that answer (1 = first named). No LLM judge, so no judge cost and no JSON-extraction rule.

### 5.5 Option (choice 5)

- **OPT_S1**: P0's 32 probes once with each provider's own search on, 96 calls. Descriptive only.

### 5.6 Length-limit rule and pre-lock check (r1, R13 S7)

The program rule of 2026-11-12 applies: no lock while any model's answer, under this study's own call settings, stops at the length limit before naming a brand, and the same test is a stop rule inside the collection (as v0.40 §4.7 and §4.8). GPT-6.2 Astra has never answered these probes in the program's record, and the persona prompts are new. The pre-lock check is a small paid step declared as non-acquisition: 3 models × 12 prompts (the 12 generic probes, each with one opening drawn from Q0 to Q4 by seed 490301) = 36 calls, about $0.67 central and $1.28 high, counted against the $100 and used in no statistic (choice 17). **Approved by Pablo on Mon 2026-12-07, 2:44 pm CT (about $1).** Before the first call the estimate is re-computed from the models and prices re-read that day; if it goes over $2, the check does not start and the runner reports to Pablo. Its record (calls, spend, any answer stopped at the length limit before naming a brand) goes into DEVIATIONS as a pre-lock, non-acquisition entry.

**Result (r4): PASS.** Run Tue 2026-12-08 with Claude Fable 5.2, GPT-6.2 Astra and Gemini 4 Carbon (§5.1), under this study's call settings (maximum output 16,384 tokens). Record: DEVIATIONS pre-lock entry and results in commit `2318d9fc`; summary `length_check/out/length_check_summary_2026-12-08.json`, SHA-256 `c32ba1dc17e0e5108210316b1eca4281cb51e71cb965757362a20cabaa63dee9`. 36 of 36 calls answered, 0 errors, 0 empty; 0 answers stopped at the length limit, so 0 stopped before naming a brand; served model ids equal the requested ids. Spend $0.8988 (Fable 5.2 $0.3054, GPT-6.2 Astra $0.1262, Gemini 4 Carbon $0.4672) against the $2.00 stop and the day's estimate of $0.6689 central, $1.2797 high, counted against the $100. Carbon spent 1.83 times the central built from Argon's v0.40 usage ($0.2557), which is why §11.1 re-estimates the Google line. Longest answer per model (output plus thinking tokens, `cost_carbon_r4_out.txt`): Fable 5.2 1,723; GPT-6.2 Astra 372; Gemini 4 Carbon 2,741 (16.7% of the cap). The calls are not acquisition, not scored and used in no statistic.

**Output cap (r4).** Google now recommends a maximum output of at least 32,768 tokens for Gemini 4 Carbon (DEVIATIONS model note, 2026-12-08). The cap stays at 16,384 for all three models, because no length-check answer of any model stopped at the limit and the longest Carbon answer used 2,741 tokens including thinking, while the stop rule above still halts the collection if any answer stops at the limit before naming a brand.

## 6. Measures computed from the answers

- **Presence, per provider:** P_m(b) = share of model m's P0 answers to the 16 probes of b's category (all five runs) that name b. **Presence:** P(b) = mean of P_m(b) over the three models. This is the study's own definition of Presence on v0.40's coder, tied to the program's Presence by citation to v1.12; v0.40 itself defined "AI share", not Presence (r1, R13 S7).
- **Ranking (reported as part of Presence, by Pablo's rule of Nov 12):** R_m(b) = mean rank of b over model m's P0 answers that name it.
- **Persona cells** (12 generic probes only): P_c(b,m) and R_c(b,m) for c in {P0, Q1, Q2, Q3, Q4}, each from 6 probes × 5 runs = 30 answers. R_c(b,m) is defined when at least 3 of those answers name b.
- **ρ_w:** v1.12 §2.5: values ranked within category (average ranks), ranks centred on the category's mean rank, Pearson r over all pooled units. Both categories must be present. n floors are set per analysis (r1, R13 S5): the primary tests need 28 units (PA) and 20 (BRAND familiarity and d′, on the covered units, read pooled because six airline units are too few to carry an airline stratum); analyses with fewer than 28 units (leave-one-category-out) are descriptive and carry no verdict.
- **α_P (reliability of Presence across providers):** Cronbach's α with the three providers as items and units as cases, on within-category centred ranks of P_m(b).
- **Reliability-corrected correlation:** ρ\*_X = ρ_w(P, X) / √(α_P · r_X), the correction for attenuation, used as a heterotrait-monotrait-type check of discriminance (Henseler, Ringle and Sarstedt 2015, *Journal of the Academy of Marketing Science* 43(1), 115–135; only the title and citation have been read (SSRN abstract page, 2026-12-03), so no threshold is taken from it. r1 (R13 B3a): the bound 0.85 is **this study's own pre-set redundancy bound**, a convention in the spirit of that literature, and a judgment, because MA and PA are related to Presence by theory; the paper says so. If the full text is read before the lock, its thresholds are quoted beside this bound and the bound does not change). r_MA2 from §3.5; r_PA = 1. Applying the correction to rank correlations is an approximation, stated in the paper.
- **Bootstrap:** units resampled within category, 10,000 resamples (seed 490020); ρ_w and α_P recomputed in each; r_MA2 is held at its pre-set value (§3.5), as in the simulation of §8; the norms' own sampling error is not in the interval, which is therefore a little narrow. A resample with α_P × r_X ≤ 0 is dropped and counted; more than 1% dropped makes the test UNDETERMINED. Percentile 95% interval throughout the discriminant family; H49_Fam keeps v0.28's locked BCa rule because it applies that study's rule unchanged.
- **Permutation tests:** 10,000 draws; p = (hits + 1)/(draws + 1).

## 7. Hypotheses and verdict rules

Verdict words: **CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED.** Two families, each with its own verdict; every test is reported, failures included. No multiplicity correction for verdicts (each rule is fixed in advance, as in v0.40 §2); Holm-adjusted p values for the persona family are printed beside it for #64.

### 7.1 Data gates (checked before any statistic)

Any failure makes the tests that use the affected data UNDETERMINED, with the reason. **G1** MC_Complete ≥ 98% of calls answered after the re-run pass; a model below 90% in a condition leaves that condition's statistics (two-model panel; verdicts at most MARGINAL). **G2** P0 Presence defined for all 35 units (a unit never named still has P = 0). **G3** the BRAND join holds at least 20 units with both values, and r_MA2 ≥ 0.70 (§3.5). **G4** α_P ≥ 0.80 (r1: at 0.50 an observed ρ_w of 0.64 already gives ρ\* of 0.90 or more; the review's figure for v0.40's α_P on the same units is 0.92 to 0.94). **G5** PA built by the frozen builder for all 35 units.

### 7.2 Discriminant family (PRIMARY): RQ1 to RQ3

| Tag | Statement | Verdict rule |
|---|---|---|
| **H49_Disc_Fam** | Presence is distinct from BRAND familiarity (fame; not CEP-based Mental Availability). | UNDETERMINED if G3 or G4 fails or more than 1% of resamples are unusable. Else **CONFIRMED iff the upper bound of ρ\*_Fam's 95% interval < 0.85 and AG_Fam > 0; FALSIFIED iff the lower bound of that interval ≥ 0.85 or AG_Fam is reversed; MARGINAL otherwise.** Reading on the covered units (n = 23; §8). |
| **H49_Disc_PA** | Presence is distinct from Physical Availability. | as H49_Disc_Fam with PA (r_PA = 1; G5 in place of G3); **primary reading on the 28 non-branchless units** (all 35 as S-All35) |

**AG_X (provider agreement against outside correlation; r0 called it CF_X).** AG_X = the mean over the three provider pairs of ρ_w(P_i, P_j) minus the mean over providers of |ρ_w(P_m, X)|. It holds when AG_X > 0 at the point value. It is reversed only when the upper bound of AG_X's bootstrap 95% interval is below zero: Presence then agrees with an outside measure more than with itself across providers. It is a reliability comparison, since three providers answering the same probes are closer to parallel forms than to different methods (§3.6), and a difference of 0.001 can no longer turn a verdict.

**Family verdict.** FALSIFIED if either is FALSIFIED; else UNDETERMINED if either is UNDETERMINED; else CONFIRMED if both are CONFIRMED; else MARGINAL.

**Why this rule and not the v0.29 rule.** v0.29 required |ρ| < 0.20 and p ≥ 0.05 against Amazon sales rank, a measure treated as unrelated. MA and PA are related to AI Presence by the framework itself (all three grow with brand size), so a near-zero correlation is not the prediction. The question is whether Presence is *redundant* with them: whether their correlation, corrected for the noise in both measures, approaches 1. The v0.28 bands (|ρ| < 0.50, 0.50 to 0.74, ≥ 0.74) and the v0.29-type cell are printed beside each verdict as readings S-v028 and S-v029, so #64 can read whichever rule it locks. r1 makes the rule symmetric: both directions use the interval against one bound (R13 B3c). §8 gives the verdict shares by simulation.

### 7.3 Discriminant family, SECONDARY

| Tag | Statement | Verdict rule |
|---|---|---|
| H49_Disc_Rec | Presence is distinct from BRAND recognition d′. | as H49_Disc_Fam with d′ in place of familiarity (same units, same bound). |
| H49_Joint (descriptive in r2) | How much of Presence's reliable variance BRAND familiarity, PA and market share explain together. | R² of Presence's centred ranks on the centred ranks of BRAND familiarity, PA and market share, divided by α_P (`v49_rules.joint_r2`), with a bootstrap 95% interval (seed 490035), on the covered units that are not branchless (about 19). **No verdict word**: with about 19 units and three predictors the interval is too wide to carry one. The paper names the units that carry the unexplained part. |

**Two scales (r1, R13 S12), kept.** The v0.28 bands (CONFIRMED below 0.50, FALSIFIED at 0.74 or above, on the raw ρ_w; BCa interval, 10,000 resamples, seed 490030, UNDETERMINED if the interval spans all three bands or n < 12) are printed beside H49_Disc_Fam and H49_Disc_Rec as reading S-v028, so a reader sees both scales and #64 can read whichever rule it locks. They answer the same question on different scales and do not change a verdict.

 (PRIMARY in design; exploratory until the floors have a simulated basis, §8): RQ4 and RQ5

Data: the 12 generic probes; conditions P0, Q0 and Q1 to Q4; 5 runs; 3 models. **Evaluable units E:** units named in at least one of the persona block's 1,080 answers (12 probes × 6 conditions × 5 runs × 3 models). **Two baselines (r1, R13 S6):** every persona statistic is computed twice, against P0 (re-asking the same prompt) and against Q0 (a neutral first-person opening), each with its own null: within each stratum (model, probe, run), the five answers of {baseline, Q1 to Q4} have their condition labels permuted; under "a persona changes nothing", the five are exchangeable. A hypothesis's verdict is the less favourable of its two versions (CONFIRMED better than MARGINAL better than FALSIFIED; UNDETERMINED if either is). The Q0 version is the one that separates a persona effect from the effect of any opening sentence.

- **Absolute shift** AS(b,m) = mean over q in Q1 to Q4 of |P_q(b,m) − P_B(b,m)|, B the baseline (P0 or Q0). **Excess shift** XS(b) = mean over models of [AS_obs(b,m) − mean AS under the null]. **T_P** = mean of XS(b) over E.
- **Rank shift** RS(b,m) = mean over the personas where R_q and R_B are both defined of |R_q(b,m) − R_B(b,m)|; excess over the null as for Presence; **T_R** = mean over units with at least one defined term.
- **Tier contrast** D_P = mean XS(b) over challengers in E minus over leaders in E. Null: tier labels permuted within category, keeping 3 airline and 4 bank leaders; one-sided.

| Tag | Statement | Verdict rule |
|---|---|---|
| **H49_Persona_P** | A buyer persona moves Presence more than re-asking does. | UNDETERMINED if fewer than 10 units in E or G1 fails for any persona condition. Else **CONFIRMED iff p < 0.05 and T_P ≥ 0.05; MARGINAL iff p < 0.05 and T_P < 0.05; FALSIFIED iff p ≥ 0.05.** Seed 490040. |
| **H49_Persona_R** | A buyer persona moves Ranking more than re-asking does. | UNDETERMINED if fewer than 10 unit-model pairs have a defined RS. Else **CONFIRMED iff p < 0.05 and T_R ≥ 0.50 rank positions; MARGINAL iff p < 0.05 and T_R < 0.50; FALSIFIED iff p ≥ 0.05.** Seed 490041. |
| **H49_Tier_P** | Challengers' Presence moves more with persona than leaders'. | UNDETERMINED if H49_Persona_P is FALSIFIED or UNDETERMINED, or E holds fewer than 5 leaders or 10 challengers. Else **CONFIRMED iff D_P ≥ 0.05 and p < 0.05; FALSIFIED iff D_P ≤ 0; MARGINAL otherwise.** Seed 490042. |

**Status of the floors (r1, R13 S6).** The 0.05 Presence floor, the 0.50 rank-position floor and the 0.25-logit floor have no stated basis yet. Until the persona simulation of §8 fixes them (**OPEN**), the persona family is exploratory and its verdict words are printed with that label. Floors are not tuned on the collected data.

**Family verdicts (reported separately).** "Persona moves the scores": CONFIRMED iff H49_Persona_P and H49_Persona_R are both CONFIRMED; FALSIFIED iff both are FALSIFIED; UNDETERMINED iff either is UNDETERMINED and neither is CONFIRMED; MARGINAL otherwise. "More for challengers": H49_Tier_P's verdict.

### 7.5 Persona family, SECONDARY

| Tag | Statement | Verdict rule |
|---|---|---|
| H49_Tier_R | Challengers' Ranking moves more than leaders'. | H49_Tier_P's rule on RS, floor 0.50 positions, gated on H49_Persona_R. Seed 490043. |
| H49_Tier_P_logit | The tier contrast holds on the logit scale. | H49_Tier_P's rule with AS computed on logit((k + 0.5)/(n + 1)), floor 0.25 logits. Seed 490044. |

**Ceiling reading, fixed now.** Under the r1 coding rule (§3.1) leaders are named in nearly every generic answer on every provider, so their Presence can only fall. (Under v0.40's exclusion rule this premise was false for the three airline leaders: the review's check gives generic-probe Presence of 0.00, 0.94 and 0.11 for American on the three providers, and a persona that changed how formally a model writes brand names would have registered as a Presence shift.) If H49_Tier_P is CONFIRMED and H49_Tier_P_logit is MARGINAL or FALSIFIED, the paper reads the result as consistent with a ceiling and does not say that leaders resist personas.

### 7.6 Descriptive (no verdicts)

Set overlap as in the outside audit: per (model, probe), Jaccard of the named sets between two P0 runs and between a P0 run and the matched persona run, and the difference. Per persona and tier: mean change in Presence, signed (do tight-budget personas shift mentions toward challengers?). ρ_w(R, familiarity) and ρ_w(R, PA), Ranking against both outside measures (r1, R13 S3). ρ_w(XS, market share). Per-provider ρ_w(P_m, familiarity) and ρ_w(P_m, PA). Partial ρ_w(P, familiarity) and ρ_w(P, PA) controlling for market share. P0 Presence against v0.40's November Presence on the same 32 probes (only Fable 5.2 is the same model; GPT-6.2 Astra replaces GPT-6 Astra, and Gemini 4 Carbon replaces Gemini 4 Argon, r4), read per provider, because P0 is a re-acquisition on one of three models and every number taken from v0.40 (α_P, §8) rests on the earlier OpenAI and Google models (r1, R13 S7; r4). C\* from the P0 answers with the locked v1.8 kernel if its inputs map onto this design (**OPEN**).

## 8. Precision, stated in advance (r1: by simulation)

r0 gave a Fisher's z illustration with α_P fixed. The review (R13, B3) showed that the real bootstrap, which recomputes α_P in each resample and resamples within categories of 10 and 25 units, is wider than that table assumed. r1 replaces the table with simulated verdict shares from the real rule and the real bootstrap (`v49_rules.py`, run by `simulate_v49_rules.py`; full output for the PA reading and the r1 designs in `simulate_v49_rules_out.txt`, for the 23-unit BRAND reading in `simulate_v49_rules_r2_out.txt`; seed 490400, 300 replicates per cell, 1,000 resamples each, so a share is good to about ±0.03).

**What the simulation is.** Synthetic data only; no v0.40 answer file, registry or survey file was opened. The one anchor from real data is a figure the review published: α_P of 0.92 to 0.94 on the 35 units, which the simulation matches with a mean inter-provider rank correlation of 0.80. τ is the true corrected correlation between Presence and the outside measure, the quantity the rule estimates; an observed ρ_w is about τ × √(α_P × r_X), so a τ of 0.7 shows up as an observed ρ_w near 0.65 at r_X = 0.95. The sampling error of the BRAND norms is not simulated beyond r_X, so the intervals are a little narrow (§6).

**Verdict shares, BRAND familiarity reading (23 units: 6 airlines, 17 banks; r_MA2 = 0.85, the pre-set value).** The last column is r0's rule, for comparison.

| True τ | CONFIRMED | MARGINAL | FALSIFIED | UNDETERMINED | r0 rule: FALSIFIED |
|---|---|---|---|---|---|
| 0.3 | 0.68 | 0.27 | 0.00 | 0.05 | 0.00 |
| 0.5 | 0.41 | 0.55 | 0.00 | 0.05 | 0.01 |
| 0.7 | 0.11 | 0.84 | 0.00 | 0.05 | 0.09 |
| 0.8 | 0.02 | 0.92 | 0.01 | 0.05 | 0.21 |
| 0.9 | 0.01 | 0.93 | 0.03 | 0.04 | 0.47 |
| 1.0 (redundant) | 0.00 | 0.79 | 0.16 | 0.05 | 0.89 |

At r_MA2 = 0.95 the same reading gives CONFIRMED 0.48 at τ = 0.5 and 0.16 at 0.7, and FALSIFIED 0.41 at τ = 1.0. At r_MA2 = 0.75: CONFIRMED 0.09 at τ = 0.7 and FALSIFIED 0.12 at τ = 1.0.

**PA reading (28 units; r_PA = 1.00).**

| True τ | CONFIRMED | MARGINAL | FALSIFIED | UNDETERMINED | r0 rule: FALSIFIED |
|---|---|---|---|---|---|
| 0.3 | 0.92 | 0.05 | 0.00 | 0.03 | 0.00 |
| 0.5 | 0.71 | 0.24 | 0.00 | 0.04 | 0.01 |
| 0.7 | 0.29 | 0.68 | 0.00 | 0.04 | 0.04 |
| 0.8 | 0.09 | 0.87 | 0.00 | 0.04 | 0.19 |
| 0.9 | 0.00 | 0.91 | 0.06 | 0.04 | 0.59 |
| 1.0 (redundant) | 0.00 | 0.26 | 0.72 | 0.02 | 1.00 |

Other cells are in the output files. In r2 the familiarity reading rests on 23 units, so the r1 tables for 35 units (a survey reading) no longer apply; they stay in `simulate_v49_rules_out.txt` for the record.

**Reading.**

1. **False positives.** The rule called CONFIRMED when the truth was 0.9 or 1.0 in at most 1% of replicates, at every reliability tried and in both readings.
2. **The expected case is MARGINAL, and at 23 units it is close to the only case.** At τ = 0.7 the familiarity test ends MARGINAL 84% of the time at r_MA2 = 0.85 (79% at 0.95), CONFIRMED 11% and FALSIFIED 0%. CONFIRMED needs a true τ near 0.5 or lower (0.41 at 0.5). The review found Presence tracks market share at ρ_w of 0.64 to 0.67 on v0.40's data, and fame is expected to track share too.
3. **FALSIFIED is nearly out of reach on the familiarity test.** At full redundancy (τ = 1.0) it calls FALSIFIED only 16% of the time at r_MA2 = 0.85 (41% at 0.95) and MARGINAL 79%. The PA reading, on 28 units, calls it 72%. r0's point rule called FALSIFIED 89% at τ = 1.0 and 47% at 0.9 on the same data, which is noise at this n. A MARGINAL familiarity verdict therefore means the study could not tell, and the paper says so.
4. **UNDETERMINED (3% to 8%)** comes from gate G4 (α_P < 0.80) in replicates where the three providers happen to agree less; it is larger at 23 units.

**Persona family.** Per unit, model and condition, 30 answers; at a naming rate of 0.5 one cell's standard error is about 0.09, and a persona-versus-baseline difference averaged over three models about 0.07 to 0.08. The excess-shift statistic subtracts the permutation null's mean, so this noise does not count as a persona effect. **Before the lock**, a simulation in the manner of v1.26 §5 (parametric bootstrap of v0.40's generic-probe answers, persona effects injected by tier) sets the expected verdict shares for no effect, an effect only for challengers, and an effect only at the ceiling, and gives the three floors of §7.4 a basis (**OPEN**; seed 490300). That step opens v0.40's generic-probe answers and is recorded in DEVIATIONS Entry 0 when it runs. The gate "fewer than 10 unit-model pairs with a defined RS" is rechecked under the r1 coding rule in the same step.

## 9. Analysis plan

1. Parity gates (§9.1). 2. Code the raw answers with v0.40's coder. 3. Data gates G1 to G5. 4. Build PA (frozen builder) and join MA2 (BRAND). 5. Compute §6's measures, then the verdicts of §7 in the order of the tables. 6. Write `outputs/v049_verdicts.json` and `outputs/v049_unit_table.csv` (per unit: P, P_m, R, PA, MA2 familiarity, MA2 d′, tier, share, XS, RS).

**9.1 Parity gates (before any v0.49 statistic).** **D-P0:** the imported coder has the SHA-256 of v0.40's lock manifest. **D-P1:** the coder, run on v0.40's recorded answers, reproduces v0.40's coded mention table for the current units exactly. It is run with the ambiguity switch as v0.40 set it (all bare aliases excluded); the primary scoring then applies the category-scoped switch of §3.1, and the per-unit difference is written to the unit table. **D-P2:** every P0 prompt sent equals v0.40's probe file byte for byte; every persona prompt equals `probes_v0_49.jsonl`. A failed gate stops scoring; the fix is logged in `anchor/DEVIATIONS.md` first.

**9.2 Exactly once.** `score_v0_49.py --run` refuses unless the lock tag is on origin and the anchor is recorded, and refuses if `outputs/SCORED_ONCE_v0_49.json` or the verdict file exists; it writes the SCORED_ONCE record (commit, start time, SHA-256 of the raw, BRAND and PA files) before any statistic. A crash after that is a DEVIATIONS entry, never a silent re-run.

**9.3 Blindness.** The AI answers and the PA counts are joined only inside the one scoring run.

## 10. Sensitivities (reported; never change a verdict)

S1 leaders by T2 (top four by share); S2 banks without the D4 brokerage and wealth holders (T3); S3 S-All35 (H49_Disc_PA on all 35 units, §3.4); S4 v0.40's exclusion of bare aliases (the r0 primary rule; the roles are reversed in r1, §3.1); S5 leave-one-category-out for every ρ_w; S6 uncentred Spearman ρ; S7 void in r2 (it was MPen in place of MMS; numbers kept so the others do not move); S8 PA secondaries (departures; offices); S9 Presence from the 6 generic probes only (the persona block's base, and the companion check for footprint cues: 5 of the 16 category probes cue footprint, one asks for the branch and ATM leader and four are region probes, which pushes ρ_w(P, PA) up); S10 void in r2 (it was the survey's exclusions); S-v028 and S-v029 readings (§7.2); **S-COI** every bank result and both discriminant verdicts also without TD Bank (34 units), and without TD Bank, Chase and American Express (32 units; Chase is one of four bank leaders, so its removal also changes the tier tests; §13); **S-rPA** ρ\* at r_PA = 0.9 and 0.8. A verdict that differs under a sensitivity is listed beside it.

## 11. Collection, cost and timing

### 11.1 Cost of model calls and hard cap

**Prices** (US$ per 1M tokens, vendor read 2026-12-08, `length_check/prices_read_2026-12-08.json`): Claude Fable 5.2 4 / 20 batch (8 / 40 standard, read 2026-12-03 in v1.26 §6.1); GPT-6.2 Astra 8 / 40; Gemini 4 Carbon 4 / 20 (standard paid tier; thinking billed as output). Search fees $10 per 1,000 (Anthropic, OpenAI), Google grounding $14 per 1,000 queries (Nov 10 list). All re-read at the lock.

**Usage:** v0.40's recorded current-arm usage on its 32 recommendation probes (`v40_raw.jsonl` at tag `v0.40-acquisition-locked`, SHA-256 `c43535e3…947f`; 96 search-off and 32 search-on records per model), re-priced. **Central** = mean per-call cost × calls. **High** = 90th percentile per-call cost × calls × 1.10 for re-sends; GPT-6.2 Astra has no record, so it uses GPT-6 Astra's tokens and doubles them in the high case (v1.26's rule). **Worst** = every call at the 16,384-token cap. Script `prereg/cost_v0_49.py`, output `prereg/cost_v0_49.json`. **Gemini 4 Carbon (r4):** v0.40 has no Carbon record, so the Google line is re-estimated from the 12 Carbon answers of the length check (§5.6), each priced from its recorded input, output and thinking tokens at $4 / $20 and scaled to 460 calls with the same central and high formulas; for OPT_S1, which has no Carbon search-on record, the token part of v0.40's Argon search-on costs is multiplied by the Carbon/Argon ratio seen with search off (1.83 central, 1.90 high), search fees unchanged. The 12 records are generic probes, not the 32 P0 probes, so the Carbon line is less certain than the other two. Script `prereg/cost_carbon_r4.py`, output `prereg/cost_carbon_r4_out.txt`.

| Design | Calls | Central | High | Worst (all at cap) |
|---|---|---|---|---|
| **MAIN** (P0 + Q0 + personas, search off) | 1,380 | **$33.75** | **$60.75** | $604.40 |
| + OPT_S1 (choice 5) | 96 | $14.24 | $29.11 | $42.05 before search fees |
| MAIN + OPT_S1 | 1,476 | $47.99 | $89.86 | |

Per model, MAIN: Fable 5.2 $7.93 / $11.20; GPT-6.2 Astra $7.91 / $24.78; Gemini 4 Carbon $17.91 / $24.77 (the Argon-based line of r3 was $9.80 / $13.07). No coding cost (deterministic coder). The Fable batches are split in 4 of at most 115 requests (worst case $37.78 each), so that no single batch alone fails the guard's cap check. The pre-lock length check (§5.6) spent $0.8988, counted against the $100. The cost file records a repository-relative input label and no local path (R13 S8). **Hard cap $100** for all v0.49 calls including re-sends; before each request the guard adds that request's worst case to the recorded spend and the requests in flight and does not send it past $100; at **$80** recorded spend the collection pauses for Pablo. The recommended design (MAIN) has a high estimate of $60.75, which leaves $39.25 under the cap and $19.25 under the $80 pause ($38.35 and $18.35 with the length check's $0.8988 counted); adding OPT_S1 brings the high estimate to $89.86, above the $80 pause though under the cap, which is one more reason OPT_S1 is not recommended. The CEP arm of r0 and r1 is gone with the survey (the cost script still prints it; it is not used).

**Trade-off stated.** One flagship per provider; five runs instead of three (adds about $9 central); personas only on the generic probes; no legacy panel (retired). Gemini 4 Carbon bills thinking tokens at S0 (11 of its 12 length-check answers recorded 591 to 1,665; v0.40's Argon recorded none), which is why its line is about 1.8 times the Argon-based one; if Carbon thinks longer on the P0 probes than on the generic probes, the cost runs above the estimate; the guard holds the cap.

### 11.2 Timing and the one-collection rule

- **Lock** [proposed]: about **Fri 2027-01-08** (the Phase 3 synthesis draft's date for #63), only when §16 is closed and a later revision says it is lock-eligible. From January 2027 the pre-registration goes to OSF Registries and the data to Zenodo (program rule of Nov 25, 2026).
- **One paid collection on the Mac at a time.** `acquire_v0_49.py --collect` refuses while any other `acquire_v*.py --collect` runs, and until t6's completion record exists.
- **Window** [proposed]: **Mon 2027-02-15 00:00 UTC to Fri 2027-03-05 23:59 UTC**, after t6's collection (Feb 12, 2027 in the program record); fallback Mon 2027-03-08 to Fri 2027-03-19. AI collection takes about one day (Fable's batches can take up to a day to return). The BRAND norms were collected in 2023 and 2024, so there is no concurrency rule.
- **After:** scoring once, then paper (academic register) and brief or report (managerial register), in time for the validated-release milestone of 4/23/2027.

## 12. Data the program does not have yet, and what it needs from Pablo

1. **CEP-based Mental Availability: not measured, and not funded.** The program has no human data linking brands to buying situations for any category, and no licensed tracker is in place. Pablo decided on Mon 2026-12-07 against a survey. The study says so, and #63's CEP-based MA cell stays UNDETERMINED. A survey remains a possible later study (r1 holds its design).
2. **BRAND familiarity and d′ (MA2): held**, free; 25 of 35 units by name, 23 with both values (§3.5). Nothing needed except reading the dataset paper for a reliability figure.
3. **Physical Availability: no purchase.** BTS T-100 and the FDIC Summary of Deposits are public and already read by v0.40's builder; the runner writes and freezes `build_pa_v0_49.py`. For consumer-goods categories, the only PA source considered (Amazon sales rank through a licensed Keepa account) is not approved and is not used.
4. **Convergent anchor:** none added (Google Trends would need v0.43's paid pulls).
5. **From Pablo:** choices 14 (no extra categories) and 17 (yes to the length check, about $1, stop above $2) were answered on Mon 2026-12-07, 2:44 pm CT. Answers to choices 12, 13, 15, 16, 18 and 20 only if he wants any default changed. No participant spend, no review board, no Prolific account.

## 13. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-acquires measurements against a brand registry fixed in an earlier phase (v0.40); it performs no new brand selection, and the registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. (1) Samsung does not compete in US airlines or US retail banking; banking has an adjacency through Samsung Wallet, which the source phase disclosed and which is disclosed here. (2) A screen recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency, for five brands of other registries (Chevrolet, BMW, Bentley, Jack Daniel's and Eucerin); every brand of the frozen v0.40 registry was screened against them on November 12, 2026, and none matched (v0.40 DEVIATIONS Entry 0). (3) A screen recorded in Arm A's DEVIATIONS Entry 0, Part E (added November 24, 2026), read the names of the holders in the frozen v0.40 registry and found three bank units with a recorded tie to Samsung Electronics America. Its record, carried here with its handling: TD Bank, "Commercial lender tie. TD Bank, N.A. issues and services the "Samsung Financing Program Account" for Samsung Electronics America", handling "Flagged. Kept in every analysis and added to S-COI (`params_arm_a.COI_FLAGGED` adds BR-00473): every bank result is also reported without TD Bank, as for the Cheil/Iris brands."; Chase, "Wallet-level tie: Chase Pay and Samsung Pay link-up announced 27 July 2018; current status not verified.", handling "Disclosed, not flagged."; American Express, "Wallet-level tie: Samsung Pay accepted on the American Express network.", handling "Disclosed, not flagged." The limit of that screen, in its words: relationships through Harman or Samsung SDS were not searched, and the airline and B2B software brands were not covered by the web check. (The quotation marks follow the review's extract of that record; the wording is checked against the record itself before the lock.) This study therefore reports every bank result and both discriminant verdicts also without TD Bank (34 units; sensitivity S-COI) and, because Chase is one of four bank leaders, also without TD Bank, Chase and American Express (32 units). It cites the v0.40 DEVIATIONS entry that closes the gap that no v0.40 entry carries these ties (**OPEN**). That screen compared names; this study's DEVIATIONS Entry 0 runs the v0.62 Part F method for the 35 units before the lock: ownership; the Cheil network (Cheil, Iris, McKinney, Barbarian); Samsung Pay and Wallet partners; Samsung financing; Harman and Samsung SDS (the two kinds Part E did not search); and supply or device deals with airlines. Agency accounts change and are not fully public, so this screen is not exhaustive. The outside measures (BTS and FDIC data and the BRAND database) are screened in the same entry before use. Acquisition, coding, and scoring are fully automated against the locked registry; this pre-registration is locked and deposited before any v0.49 call; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Text of the locked v1.26 pre-registration's §10 paragraph (tag `v1.26-prereg-r1`) with study-specific changes, listed in `CHANGES_r0_to_r1.md`: the automotive, headphones, Tesla and Hyundai sentences are removed because no such unit is here; the agency sentence is rewritten for this registry; the items of record are three and the third is Arm A Part E; one sentence adds the Part F method run for the 35 units; one adds the screen of the outside measures; "against the locked registries" reads "against the locked registry"; "before any v1.26 call" reads "before any v0.49 call". The first sentence, the non-exhaustive caveat and the last sentence are unchanged. The ties named in CLAUDE.md and v0.62 Part F belong to the omnibus registries, which this study does not use; the Arm A Part E record does apply.)

**Funding.** Self-funded.

**Ethics.** Not applicable; no human subjects (public model APIs, public official data, a published de-identified norms dataset).

## Use of AI tools {-}

During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study design, analysis and writing. The author reviewed and edited all content and takes full responsibility for it.

## 14. Design rules for outcome-study pre-registrations (checklist)

This is a validity study without an outcome, so most of the seven rules (project doc `claude/design-rules-11a-r0-draft.md`) do not bite.

| Rule | Status | Where |
|---|---|---|
| 1. Outcome rates by band | Not applicable: no outcome | §7 |
| 2. The shape, written in advance | Met: every statistic, gate, floor and seed is fixed before data | §6, §7 |
| 3. Pooled and within category | Met: ρ_w is within category, pooled; leave-one-category-out reported | §6, §10 S5 |
| 4. Each brand once | Met: each unit enters each test once, unweighted; market share only as a covariate | §3.1, §7.6 |
| 5. Data as it stood | Met: v0.40's registry and files by SHA-256; every answer saved as returned; PA from fixed vintages; the BRAND file by SHA-256 | §0, §3.4, §9 |
| 6. Stability before fit | Met: no threshold tuned on new data; reliabilities enter by a fixed formula. v0.40's old answers were looked at for r1 by review R13 (Presence by unit and provider, α_P, and its correlation with market share; no PA count was correlated with Presence), and the coding rule and gate G4 were set with that in view; recorded in DEVIATIONS Entry 0 | §6, §7 |
| 7. A baseline for reversion | Not applicable: no ranked group is followed over time; the persona tests use a re-asking null | §7.4 |

## 15. Limitations

1. **The human measure is fame and recognition memory, not CEP-based Mental Availability.** The survey is not funded. #63's CEP-based MA cell stays UNDETERMINED, and nothing in this study supports or refutes the claim that Presence is distinct from Mental Availability as defined by buyer links to buying situations.
2. **n is small:** 23 units for the BRAND tests (6 airlines, 17 banks) and 28 for PA (§8). The familiarity test can rarely return CONFIRMED or FALSIFIED; MARGINAL is the expected verdict.
3. Two US categories, English, 35 units.
4. PA measures the presence part of Physical Availability only; PA_bank misses digital availability (§3.4); PA_air counts airports, not frequency or capacity; r_PA = 1 is a convention (S-rPA reports 0.9 and 0.8).
5. The BRAND norms are two to three years older than the answers, and their reliability figure is the published one or a pre-set value (choice 20).
6. Four persona sentences, placed in the user turn; a system-prompt or memory placement, other personas and search on are untested. The 2 × 2 confounds life stage with occupation, and budget with the need probes (§5.2).
7. Seven leaders: the tier test rests on a small group.
8. GPT-6.2 Astra's cost has no recorded usage (proxy, doubled in the high case).
9. The correction for attenuation is applied to rank correlations, an approximation.
10. API answers, not consumer apps (the open limitation agreed on Nov 11 from the literature check, item D).
11. The study has no convergent measure of its own and does not complete a multitrait-multimethod matrix (§3.6).

## 16. Open items before the lock

Closed in r1: the precision table by simulation (§8); the symmetric rule and gates G3 and G4 (§7); the COI text (§13). Closed in r2: the survey (decided against), the BRAND coverage count by name (§3.5). Closed in r3: choice 14 (no extra categories) and the go for the length check (choice 17), both Pablo, Mon 2026-12-07, 2:44 pm CT. Closed in r4: the length check (item 10, PASS); the Google model updated to Gemini 4 Carbon from the vendor read of 2026-12-08 (item 2 stays open for the re-read at the lock).

1. Study id v0.49 re-checked (no tag, no `osf/v49` history); both roadmap files updated in the lock commit.
2. Models re-read on the vendors' pages (§5.1); cost re-estimated if a model or price changed.
3. Choices 12, 13, 15, 16, 18 and 20 answered or left at their defaults (14 and 17 decided in r3).
4. The reliability figure of the BRAND norms read from the dataset paper (choice 20); the MA2 join table frozen (§3.5); whether Truist and Ally have usable values confirmed inside the scoring join (this lane did not read values).
5. `build_pa_v0_49.py` written and frozen; T-100 months fixed; PA counts produced only inside scoring.
6. The persona simulation that gives the persona floors a basis (§8); the persona tests stay exploratory until then.
7. DEVIATIONS Entry 0 completed: the COI screen by the v0.62 Part F method for the 35 units (§13), the screen of the outside measures, and the v0.40 entry that closes the gap in its record of unit ties. The Arm A Part E quotes are checked against the record.
8. Kit: `build_probes_v0_49.py`, `probes_v0_49.jsonl`, `acquire_v0_49.py` (guard, journal, re-run pass, window, one-collection check, 4 Fable batches), `score_v0_49.py` (imports `v49_rules.py`; the joint-R² bootstrap and the persona statistics still to be written, with tests on synthetic data), a dry run on fake providers with every socket blocked, and the lock manifest. v0.40's coder, probes and registry by tag and hash (the branch has no `osf/v40`).
9. Coordination with #64 settled (choice 18) before either locks.
10. *(closed in r4: the pre-lock length check ran Tue 2026-12-08, PASS: 36 of 36 answered, 0 errors or empty, 0 stopped at the length limit, 0 before naming a brand; spend $0.8988; commit `2318d9fc`, summary SHA-256 `c32ba1dc17e0e5108210316b1eca4281cb51e71cb965757362a20cabaa63dee9`; §5.6.)*
11. *(closed in r3: no extra categories, Pablo, Mon 2026-12-07, 2:44 pm CT.)*

## 17. Files (branch `mapa-discriminant-prereg`)

Under `osf/v49/prereg/`: this draft (`PRE_REGISTRATION_v0_49_DRAFT_r4.md`; r0 to r3 beside it, unchanged); `CHANGES_r0_to_r1.md`, `CHANGES_r1_to_r2.md`, `CHANGES_r2_to_r3.md` and `CHANGES_r3_to_r4.md`; `cost_v0_49.py` and `cost_v0_49.json`; `cost_carbon_r4.py` and `cost_carbon_r4_out.txt` (the Gemini 4 Carbon line, r4); `length_check/` (the pre-lock length check, its prices read and its results); `v49_rules.py`, `test_v49_rules.py` (17 tests, synthetic data), `simulate_v49_rules.py` with outputs `simulate_v49_rules_out.txt` (r1 designs) and `simulate_v49_rules_r2_out.txt` (23-unit BRAND reading). `osf/v49/DEVIATIONS.md` holds Entry 0 and the pre-lock length-check entry with the model note. Everything in §16 item 8 not listed here is to come.

## Summary for Pablo (three lines)

- **What it tests:** whether AI Presence is distinct from BRAND familiarity and recognition (fame and recognition memory, 23 units) and from Physical Availability (airports served, counties with branches; 28 units), and whether a buyer persona moves Presence and Ranking, more for challengers than for leaders. No survey; the CEP-based Mental Availability cell of #63 stays UNDETERMINED. Expect MARGINAL as the most likely verdict on the familiarity test (§8).
- **What it costs:** model calls $33.75 central, $60.75 high (1,380 calls), under the $100 cap; no participant spend.
- **When it could run:** lock about Jan 8, 2027; collection Feb 15 to Mar 5, 2027, after t6; paper before the Apr 23, 2027 milestone. r4 is not lock-eligible until §16 is closed.
