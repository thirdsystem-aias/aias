---
title: "AIAS v0.49: Discriminant validity against Mental and Physical Availability, with a buyer-persona module"
subtitle: "Pre-registration DRAFT r1 (not locked, not lock-eligible)"
date: "Monday, December 7, 2026"
---

AIAS™ Measurement Program, Third System™. Full study list **#63**, "Discriminant validity vs Mental and Physical Availability" (validated-release track, estimated 4/23/2027), with the **buyer-persona module** Pablo agreed on Wed Nov 11, 11:22 pm ("ok plan updates": whether Presence and Ranking move with the buyer persona, more for challengers than for leaders, placed inside a validity study not yet locked if it moves no date). Pre-registration **DRAFT r0**, written Thu 2026-12-03 (afternoon, US Central) by lane C2 of the control chat. Nothing is locked yet: there is no tag, OSF deposit, paid call or survey. Branch `mapa-discriminant-prereg` (from `origin/coverage-wording-prereg` at `a63b6ed`). Study id **v0.49 is provisional** (§0).

Pre-registrant: Pablo Ulpiano González Castro.

**r1 status (read this first).** r1 is a design draft for decisions. It is not lock-eligible, and the 24-hour approval rule does not start until §16 is closed and a later revision says so in its first line. Silence on any choice below means no survey, no spend and no lock. r1 answers the independent pre-lock review R13 (5 blocking, 13 should-fix, 10 nits); `CHANGES_r0_to_r1.md` beside this file lists every finding with its fix or the reason it was not taken. r0 is unchanged beside it. r1 was written Mon 2026-12-07 by lane C14 of the control chat, and the rule simulation of §8 uses synthetic data only (its record is in DEVIATIONS Entry 0).

**Marks.** **OPEN** = not settled in r0; each is closed before the lock (§16). **[proposed]** = a value or rule this draft chose; it stands as written at the lock unless changed by a later draft.

## For Pablo: what this is, in plain words

The program says AI Availability is a third kind of brand availability beside Mental Availability (MA: how readily buyers think of a brand in buying situations) and Physical Availability (PA: how easy it is to find and buy). That claim needs evidence that AI Presence measures something beyond MA or PA. The earlier tests were partial: v0.26 used Amazon sales rank (a method the program no longer uses), v0.28 used human familiarity norms on 24 tech brands and could not decide, and neither measured MA itself.

This study measures all three on the same brands at the same time: the frozen v0.40 registry of US airlines (10 units) and US retail banks (25 holders).

- **PA** comes from official data the program already uses, free: airports each airline serves (BTS T-100) and counties where each bank has a branch (FDIC Summary of Deposits 2026).
- **MA** has to be collected. The program holds no category-entry-point (CEP) data on people. The proposal is a short survey of US category buyers on Prolific, built on Romaniuk's method (which brands people link to each buying situation). It needs your go for the participant spend (about $1,440 to $1,543 under the assumptions in §4.5), an ethics (IRB) determination before fielding, and an account decision (§12). Without it, MA falls back to the BRAND database's familiarity norms (free, archived, 23 of the 35 units), which measure fame, not MA.
- **Persona module**, same collection: the 12 generic recommendation questions are asked again with four short buyer descriptions ("I'm a 68-year-old retiree, and money is tight.") and once with a neutral opening ("I'm looking for some advice.") as a control. It tests whether Presence and Ranking move with the persona more than when the same question is simply asked again, and whether challengers move more than leaders. Leaders are fixed now from official market shares: American, Delta, United; Chase, Bank of America, Wells Fargo, Citi.
- **Models:** the newest generally available flagship of each provider, re-read on the vendors' pages at the lock. Today's reading (v1.26, Dec 3): Claude Fable 5.2, GPT-6.2 Astra, Gemini 4 Argon.
- **Size and cost (model calls):** 3 models × 460 calls = **1,380 calls; $25.64 central, $49.05 high** (from v0.40's recorded usage at today's prices). Options: search-on arm +$13.59 / +$28.15; CEP arm +$7.80 / +$14.93. A small pre-lock length check, about $1 (choice 17). Pause at $80, hard stop at $100.
- **When:** for the recommended design (with the survey) the lock is Fri Jan 29, 2027 at the earliest, and depends on the ethics board's calendar; Jan 8 applies only if there is no survey. Collection in a free slot after t6's (Feb 12, 2027 in the program record): proposed Mon Feb 15 to Fri Mar 5, 2027, survey in the same window. The persona module adds calls but no calendar time, so it moves no date.

### What result to expect

**The most likely verdict is MARGINAL.** The pre-lock review found Presence tracking market share at a rank correlation of 0.64 to 0.67 on v0.40's data, and mental availability is expected to track share too. At a true corrected correlation of 0.7 the simulation of §8 (synthetic data, 35 units, MA1 reliability 0.95) gives CONFIRMED 27%, MARGINAL 71% and FALSIFIED 0%. At 0.5 CONFIRMED is 74%. At full redundancy (1.0) FALSIFIED is 68% and CONFIRMED never happens; the rule called CONFIRMED when the truth was 0.9 or 1.0 in at most 1% of runs in every design tried. So a clean CONFIRMED needs a lower true correlation than the framework itself predicts, and what the study can deliver at this n is an estimate with an honest interval. Two more categories would raise CONFIRMED at 0.7 from 27% to 65% (choice 14). The family verdict is UNDETERMINED whenever the survey is not run, even if PA is CONFIRMED.

### Choices for Pablo (each has a recommendation; silence means no survey, no spend and no lock)

1. **Study number v0.49** (free; §0). Recommended: yes.
2. **Brands: the v0.40 registry's 35 current units.** The omnibus registries (v0.19 to v0.23) were considered: the BRAND database covers about 8 of their 112 units and no PA source exists for them without a licensed Amazon feed (not approved). Recommended: v0.40.
3. **Collect MA with a survey (MA1).** Recommended: yes. It needs your explicit yes, together with the participant spend, the Prolific account type and the review route (§12). Without it the study can test familiarity only, and #63's MA cell stays UNDETERMINED.
4. **CEP arm (option):** ask the models the survey's 28 buying situations too, so Coverage can be compared with the human CEP links. Recommended: yes if choice 3 is yes.
5. **Search-on arm (option).** Recommended: no; Presence stays the program's search-off measure.
6. **Discriminant verdict rule:** reliability-corrected correlation against a 0.85 bound, symmetric: CONFIRMED when the 95% interval lies below it, FALSIFIED when it lies at or above it (§7.2), with the v0.28 bands and the v0.29-type rule printed beside it. Recommended: yes. The Phase 3 synthesis draft r0 (§5.3, not locked) reads discriminance with the v0.29-type rule (|ρ| < 0.20), which fits an unrelated measure such as sales rank but not MA or PA, which are related by theory; the two documents cannot both lock as they stand (choice 18).
7. **Leader rule:** the fewest top-share units holding at least half of the category's share (§3.2). Recommended: yes; top-4 as a sensitivity.
8. **Four personas** in a 2 × 2 of life stage and budget (§5.2). Recommended: yes.
9. **Five runs per cell.** Recommended: yes (cost above).
10. **Track label.** The Full study list of Dec 1 files #63 under "Validated AIAS 5.0"; the brief for r0 said 6.0. Recommended: 5.0, because the Phase 3 draft records AIAS 5.0 as the third and final validated release (not 6.0). Nothing else depends on it.

#### Questions table: design choices r1 took from review R13

Each row has the default r1 built in (R13's recommended option), the alternative, and what each costs. Answer only the ones you want changed; but note that rows 11, 14 and 17 need an explicit yes to start (silence means the default is not spent).

| # | Question (R13 finding) | Default built into r1 | Alternative | What each costs |
|---|---|---|---|---|
| 11 | Survey inside this study, or as an addendum? (B5) | One study; lock held until the survey items close (target Jan 29). | Lock the AI side, PA and MA2 first (Jan 8); register the survey as an addendum; H49_Disc_MA stays UNDETERMINED until then. | Default: later lock, tied to a board's calendar, but one clean discriminant claim. Alternative: earlier lock, but the MA leg, the one that matters, comes later. |
| 12 | Count bare brand names (Delta, United, American...) in answers to their own category? (B2) | Yes, primary; v0.40's exclusion is sensitivity S4. | Keep v0.40's exclusion as primary. | Default departs from v0.40's primary rule (parity gate D-P1 still holds). Alternative keeps continuity, but R13's numbers show the four largest airlines near zero Presence on two providers, which biases toward CONFIRMED. |
| 13 | Verdict rule shape (B3) | Symmetric: interval against 0.85 both ways; 0.85 called this study's own bound; G4 raised to 0.80. | r0 rule (FALSIFIED on a point value of 0.90 or more). | Default calls FALSIFIED rarely and MARGINAL often (§8); the r0 rule can falsify on noise. |
| 14 | Add two categories (for example hotels, telecoms) to double n? (B3f) | No. n stays 35 (28 for PA). | Yes, n about 70. | Default: expected verdict is MARGINAL at true values of 0.7 and above (§8). Alternative: power rises (§8), but two new registries, PA sources and 28 more CEP sentences; survey cost grows with blocks (roughly proportional, so about +$1,400 to +$1,500 if two blocks are added; an estimate), AI calls about +$9 central; lock slips. |
| 15 | Which units carry the primary PA test? (S4) | 28 units: 10 airlines and 18 branch banks; all 35 as sensitivity S-All35. | All 35 primary. | Default loses 7 units of n; alternative rests the verdict on units the draft calls invalid. |
| 16 | Neutral-opening control Q0 for the persona module (S6) | Yes: +180 calls, about +$3.35 central. | No control. | Without Q0, a persona effect cannot be told from any first-person opening. |
| 17 | Small paid length check before the lock (S7) | Yes: 36 calls, about $0.67 central, $1.28 high, counted against the $100. Needs your explicit yes. | Skip it, with a written reason. | Skipping risks a stop for length in the middle of the collection. |
| 18 | One rule with #64 for the MA and PA cells (B3.6) | #64 adopts this study's symmetric rule and Presence-only scope; Ranking reported descriptively. | #64 keeps the v0.29-type rule; this study stays out of its EXT cell. | Both cannot lock as they stand; the default needs a change to #64's draft. |
| 19 | Reliability of MA1 (B5.5) | The lower of a respondent split and a CEP split (gate G3 at 0.70). | Respondent split only. | The lower value raises ρ\* and makes CONFIRMED harder, which is the honest direction. |

## 0. Status, scope and lineage

| Field | Value |
|---|---|
| Status | **DRAFT r1**, Mon 2026-12-07, answering review R13 on r0 (Thu 2026-12-03, unchanged). Not lock-eligible. Not locked; no tag; no OSF deposit; no paid call; no survey response. |
| PHASE_ID | **v0.49, provisional.** Checked Thu 2026-12-03 after `git fetch`: no tag `v0.49*` (local or fetched); no commit on any ref touches `osf/v49`; on every remote branch the only text naming v0.49 is the roadmap file `kickoffs/aias_roadmap_ssot.md`, which lists v0.49 as "RS substrate replication: automotive", and the master roadmap (`Try system book/aias_roadmap_ssot.md`) lists it as "RS × Identity Load moderator test". Both are Ranking Paper B studies, closed with Ranking on Nov 12 and never run (Full study list rows 6 to 11). v0.47 is provisional for t6 (STATUS.md) and v0.48 is Option B (tag `v0.48-prereg-r1`). Re-checked at the lock. **r1 condition (R13 S9):** the lock commit also updates both roadmap files so that the v0.49 line reads this study and the closed Ranking rows carry no number; this sentence stays in §0 so a reader of an old roadmap copy is not misled. |
| Study list | #63 (validated-release track, est. 4/23/2027) plus the "After AIAS 6.0" row "Buyer-persona sensitivity" (agreed Nov 11, 11:22 pm: inside a validity study not yet locked if it moves no date, otherwise after 6.0) |
| PHASE_TYPE | Validity study with **new acquisition** (paid model calls; hard cap $100) and **outside measures** (public official data; an archived human-norms dataset; a new survey if choice 3 is yes) |
| Inherits, unchanged | v0.40's frozen registry (current units, shares, aliases; `registries/out/airlines_current.csv` SHA-256 `cac2b51d…1f05281`, `banks_current.csv` `d0ff94d0…2fa2`, `build_manifest.json` `ee8a6cc6…47a3`, at tag `v0.40-prereg-r1`); v0.40's 32 recommendation probes verbatim (`probes_v0_40.json` `be662701…b306`); v0.40's mention coder with one scoped change (§3.1); v1.12's ρ_w; v1.17's precision figures |
| Feeds | Phase 3 construct-validity synthesis (#64), draft r0 (branch `phase3-prereg-r0`, `5e4e3f0`), §5.3: "one Mental Availability measure (MA) and one Physical Availability measure (PA), as #63 locks them". **Scope (R13 S3):** this study tests Presence only, on 35 units; Ranking is reported descriptively against MA and PA; Coverage, C\* and Grounding are not tested here, so #64's EXT cell cannot be CONFIRMED from this study alone. |
| Earlier record | v0.26 (SSRN 6847678): Presence × Amazon sales rank, pooled ρ = −0.0002, n = 88, collected by scripted browsing (no longer used: program rule of Nov 10, 2026). v0.28 (SSRN 6865478): Presence × BRAND recognition d′ CONFIRMED (ρ = 0.379), × familiarity UNDETERMINED (ρ = 0.593, BCa [0.18, 0.83], n = 24). v0.29 (SSRN 6870778): MTMM baseline CONFIRMED (C3 = 0.7409) from legs on different panels and categories. |

## 1. Background: what the record leaves open

1. **No MA measure yet.** v0.28 measured familiarity and recognition, which are fame and memory norms, and named the gap itself: "a direct mental-availability comparison using category-entry-point measures, which requires a brand-level dataset the present study could not source without primary human-subjects collection" (v0.28 paper, §6). Romaniuk's MA metrics are built from category buyers' links between brands and buying situations: mental market share, "the share of the brand's links to category entry points relative to competitors", and mental penetration, "the proportion of category buyers that link the brand to at least one category entry point" (wording from an interview transcript (Romaniuk, Big Eye Agency, read 2026-12-03), to be replaced before the lock by the definitions as the book states them (open item 4); method in Romaniuk 2023, *Better Brand Health*, ch. 5 "Mental Availability and Category Entry Points").
2. **PA was measured once, indirectly.** v0.26 read one channel's sales rank (Amazon), which mixes sales with availability, by a method the program no longer uses, against a recognition count that sat at its ceiling in one category.
3. **Different brands, panels and dates.** v0.29's legs came from different categories and the six-model legacy panel, which has retired. No study has put AI Presence, MA and PA on the same brands in the same weeks on the newest models.
4. **Small n.** v0.28's familiarity test was undecided at n = 24. This study has 35 units and states its precision in advance (§8).
5. **Persona.** v0.40's limitation 10: every question was asked without a persona; one outside audit found leaders about 80% the same across personas while mid-market brands swapped up to 75% of the recommended set (Jack, Lehman, Maloney and Xu, arXiv 2605.30207, May 2026; one day, 2,000 runs, authors at Unusual). That is the lead this module tests.

## 2. Research questions

- **RQ1 (MA).** On the same brands and in the same weeks, is AI Presence distinct from Mental Availability among category buyers, after allowing for the unreliability of both measures?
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
- **PA_bank** [proposed]: the number of US counties with at least one office of the holder in the FDIC Summary of Deposits 2026 (data as of June 30, 2026; the vintage of v0.40's registry, and the latest before the 2027 survey). Secondary: offices (v0.40 registry column `offices`).
- Both are counts without sampling error. Their reliability is set to 1 in the primary verdict, and ρ\* is also reported at r_PA = 0.9 and 0.8 (S-rPA), because a count without sampling error is not a measure with reliability 1 for the construct (r1, R13 S4). Both measure the presence part of Physical Availability (coverage) only, without prominence or relevance: a fair proxy, not the construct. Builder `build_pa_v0_49.py` reuses v0.40's raw-data readers; **OPEN** (written and frozen before the lock; the T-100 months are fixed at the lock).
- Known limit, stated now: branch footprint misses digital availability. Seven bank holders have at most 22 offices (Morgan Stanley 2, Goldman Sachs / Marcus 5, Charles Schwab 3, American Express 1, Ally 1, HSBC 22, UBS 1), so their PA_bank is near zero by construction. **r1 (R13 S4):** the primary H49_Disc_PA reading uses the 28 units that are not branchless (10 airlines, 18 banks); the all-35 reading is sensitivity S-All35. Online-first units (Ally, Charles Schwab, American Express, Goldman Sachs / Marcus) have a known mismatch between footprint and ease of buying, and a primary verdict should not rest on units this section calls invalid. The T-100 threshold (52 departures) is fixed here and its months at the lock.

### 3.5 Mental Availability

- **MA1, primary, must be collected (choice 3):** CEP-based mental market share (MMS) per unit from the survey of §4. Mental penetration (MPen) and network size (NS) are reported without a test. The competitor set for MMS is closed (r1, R13 S10): the category's 10 airline units and 25 bank holders; large brands outside the registry and near-floor names are not on the list, and the paper says so. One usage question per block (which of these have you used in the last 12 months) is added, so the paper can show the user and non-user pattern.
- **MA2, secondary, archived, free:** BRAND database familiarity (1 to 7) and recognition d′ (Raffaelli, Bocchi, Estes and Adelman 2025, *Behavior Research Methods* 57, 17; ResearchBox 1892, `BRAND_dataset.xlsx`, SHA-256 `1a440cee…7ce5`, the file v0.28 used, present on the Mac). It covers **23 of the 35 units** with both values: airlines 6 (American, Delta, United, Southwest, JetBlue, Alaska); banks 17 (Chase, Bank of America, Wells Fargo, Citi, U.S. Bank, Capital One, Morgan Stanley, Goldman Sachs, PNC, Charles Schwab, Fifth Third, Huntington, Citizens, M&T Bank, KeyBank, Regions, American Express). Missing or blank: Frontier, Allegiant, Breeze, Sun Country, Truist, Ally, TD Bank, BMO, First Citizens, HSBC, UBS, Pinnacle. The norms were collected in 2023 and 2024, two to three years before this study. Join table frozen before the lock (**OPEN**; Chase's row is "Chase", not "JP Morgan").
- MA2 measures fame and recognition memory, not CEP-based MA. If MA1 is not collected, MA2 is the only human measure and the study says so in its title and abstract.

### 3.6 No new convergent anchor

The program's convergent anchor (Presence × Google Trends, v0.25 and v0.43) needs paid pulls that belong to v0.43; none is added. The study has no convergent measure of its own, so it does not complete a multitrait-multimethod matrix (r1, R13 S2). The provider-agreement comparison inside it (RQ3) is a reliability comparison, because three providers answering the same probes are closer to parallel forms than to different methods.

## 4. The MA survey (MA1; only if choice 3 is yes)

### 4.1 Buying situations (CEPs)

14 CEPs per category, 2 for each of the program's seven cue types (W), built under v1.12's rules for situation sentences (`osf/methodology/v1_12/prereg/cep_sets_v1_12.md` §1; no brand, no superlative, no price or quality claim). 28 sentences in all, frozen before the lock and checked by v0.40's alias detector (MC_BrandFree). **OPEN** (drafted in r1). The same sentences feed the optional CEP arm (§5.5).

### 4.2 Respondents and screening

US adults on Prolific (resident in the United States, fluent in English, approval rate 95 to 100%, at least 100 previous submissions, desktop or laptop; the screen v1.11 Paper B used). In-survey screener: the airline block goes to respondents who flew on a US airline in the last 12 months; the bank block to respondents with a checking or savings account at a US bank or credit union. Quotas [proposed]: **300 completed airline blocks and 300 completed bank blocks**; recruitment stops when both are met. **Sample arithmetic (r1, R13 B5.3).** 300 airline blocks from 450 respondents needs 66.7% of them to have flown a US airline in the last 12 months. The incidence is not known here; from the reviewer's memory about half of US adults fly in a year, which would need about 600 respondents without a prescreener. Whether one respondent answers both blocks (28 grids) or only the block they qualify for, and the time it takes, are set by the soft launch and not assumed. From memory, Prolific does not allow unpaid in-survey screen-outs, so a prescreener or a paid screen-out is needed; the current policy is read before the soft launch (**OPEN**), and either changes the cost. The budget in §4.5 is a range until the soft launch reports. No name or email is collected; the Prolific ID is replaced by a code before analysis (v1.11 Paper B's consent wording, adapted).

### 4.3 Task

Per block: the category's 14 CEP sentences in random order; for each, "Which of these [airlines / banks], if any, do you link with this?" with the category's units as a pick-any list (consumer-facing names only, no logos; order randomized per respondent; display names as in §4.3a) and "None of these". Two attention checks fixed before the lock. Exclusions fixed in advance: failed attention check; completion under one third of the median completion time of all completed responses (computed once, before any exclusion); all brands ticked for every CEP. The pick-any grid is the draft's choice; whether it matches Romaniuk's published format is checked against *Better Brand Health* ch. 5 before the lock (**OPEN**).

### 4.3a Display names (r1, R13 B5.2)

Each unit is shown under the name a consumer would use, and links to any of its coder aliases are summed on both sides, so MA and Presence are counted on the same objects. Registry labels such as "Chase (JPMorgan Chase)" are not shown to respondents. Mappings known now: Alaska Airlines shown as "Alaska Airlines / Hawaiian Airlines"; Capital One as "Capital One / Discover"; Goldman Sachs as "Goldman Sachs / Marcus"; Morgan Stanley as "Morgan Stanley / E\*TRADE"; First Citizens as "First Citizens / CIT". The full table for all 35 units is built from the registry's alias columns and frozen before the lock (**OPEN**).

### 4.4 Metrics

Among a category's retained respondents: **MMS(b)** = links to b over all links to the category's units; **MPen(b)** = share of respondents linking b to at least one CEP; **NS(b)** = mean CEPs linked to b among those who link it at all. **Reliability r_MA** is the lower of two values (r1, R13 B5.5). (a) Respondent split: respondents split at random into halves within category, MMS computed per half, ρ_w between halves, Spearman–Brown corrected; median over 1,000 splits (seed 490010). (b) CEP split: a category's 14 CEP sentences split at random into 7 and 7, MMS computed per half over all retained respondents, ρ_w between halves, Spearman–Brown corrected; median over 1,000 splits (seed 490011). Split (a) measures respondent sampling error only and is close to 1 by construction with 300 respondents; split (b) measures error from the choice of CEPs.

### 4.5 Cost of the survey (not model calls; outside the $100 cap; needs Pablo's go)

Prolific's researcher pricing (page dated Oct 9, 2026, read 2026-12-03): platform fee 33.3̅% of rewards for Academic or Non-profit accounts (institutional email required), 42.857% for corporate accounts; VAT, where it applies, on fees only; minimum pay $8.00 per hour, recommended minimum $12.00 per hour. **Assumptions [proposed]:** 450 respondents to fill both quotas, 12 minutes each, paid at $12.00 per hour ($2.40 each). **Rewards $1,080; with fees $1,440 (academic) to $1,542.86 (corporate).** A soft launch of 20 respondents (about $64 to $69 at the same rates) measures the real time and airline qualification rate before the main fielding; the final budget is set in r1 from it. v1.11 Paper B is the precedent: its Prolific payments sat outside the per-paper cap and were approved by the author. **Not in this budget:** review fees, if the board charges any, and Pablo's own time as investigator (forms, possibly training); both are unknown at r1 (§4.6). Whether v1.11 Paper B had an ethics determination could not be checked from this branch and is recorded in DEVIATIONS Entry 0 before the lock.

### 4.6 Ethics

A survey of people is human-subjects research. Before any response is collected, the protocol needs a determination from an institutional review board (an anonymous adult survey about brand associations would ordinarily seek exempt review, but the determination is the board's to make). Which board reviews it, and its time and cost, are not known at r1 (**OPEN**, §12). The target lock date of 2027-01-29 has no basis until the board names its turnaround; if the author's institution does not review faculty studies, an independent board is a paid service, and its fee is not guessed here.

### 4.7 Consent and data handling (r1, R13 B5.7)

Written and frozen as `survey/consent_v0_49.md` before the lock (**OPEN**). It will state: age 18 or older; the right to stop at any time before submitting, and how to ask for removal afterwards; the pay rate shown to participants ($12.00 per hour); which Prolific demographics are exported and that none is deposited; the retention period; that the Prolific ID is replaced by a code, that the author alone holds the key, and that the key is destroyed at deposit [proposed]; and the conflict-of-interest disclosure if the board asks for one. The two attention checks are written and frozen in the same folder.

## 5. AI collection

### 5.1 Models (rule, and today's reading)

Rule: the newest generally available flagship of each provider, from the vendor's own pages, restricted and pre-release models out. Reading of 2026-12-03 (v1.26 §3.2 and `model_verification_v1_26.json`): **Claude Fable 5.2** (`claude-fable-5-2`; Message Batches API, as v0.40), **GPT-6.2 Astra** (`gpt-6.2-astra`; marked Latest, released Nov 17, 2026), **Gemini 4 Argon** (`gemini-4-argon`; GA Oct 13, 2026). Excluded then: Gemini 4 Carbon and Claude Mythos 5.2 (restricted), GPT-6.2 Sol (newer generation but priced and described as a tier below Astra, v1.26 §3.2). **Re-read at the lock** and again within 48 hours before the first call (availability record); if a newer generally available flagship exists at the lock, it replaces its provider's model and the cost is re-estimated before the lock. A model retired during the window: v0.45 §4.3's replacement rule, with a DEVIATIONS entry before the replacement's first call; a replacement after the lock also needs a cost re-estimate against the cap.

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

### 5.5 Options (choices 4 and 5)

- **OPT_CEP** (only with the survey): the 28 CEP sentences of §4.1 as AI probes in Paper A's template (`<situation> Which <noun> brands would you suggest? Name several brands.`, v1.12; nouns frozen in r1), 3 models × 5 runs = 420 calls. Gives Coverage (Cov\*, v1.12's definition) on these units and a human-AI comparison on identical situations. Its hypotheses would be added in r1 if chosen.
- **OPT_S1**: P0's 32 probes once with each provider's own search on, 96 calls. Descriptive only.

### 5.6 Length-limit rule and pre-lock check (r1, R13 S7)

The program rule of 2026-11-12 applies: no lock while any model's answer, under this study's own call settings, stops at the length limit before naming a brand, and the same test is a stop rule inside the collection (as v0.40 §4.7 and §4.8). GPT-6.2 Astra has never answered these probes in the program's record, and the persona prompts are new. The pre-lock check is a small paid step declared as non-acquisition: 3 models × 12 prompts (the 12 generic probes, each with one opening drawn from Q0 to Q4 by seed 490301) = 36 calls, about $0.67 central and $1.28 high, counted against the $100 and used in no statistic (choice 17).

## 6. Measures computed from the answers

- **Presence, per provider:** P_m(b) = share of model m's P0 answers to the 16 probes of b's category (all five runs) that name b. **Presence:** P(b) = mean of P_m(b) over the three models. This is the study's own definition of Presence on v0.40's coder, tied to the program's Presence by citation to v1.12; v0.40 itself defined "AI share", not Presence (r1, R13 S7).
- **Ranking (reported as part of Presence, by Pablo's rule of Nov 12):** R_m(b) = mean rank of b over model m's P0 answers that name it.
- **Persona cells** (12 generic probes only): P_c(b,m) and R_c(b,m) for c in {P0, Q1, Q2, Q3, Q4}, each from 6 probes × 5 runs = 30 answers. R_c(b,m) is defined when at least 3 of those answers name b.
- **ρ_w:** v1.12 §2.5: values ranked within category (average ranks), ranks centred on the category's mean rank, Pearson r over all pooled units. Both categories must be present. n floors are set per analysis (r1, R13 S5): the primary tests need 28 units (PA) and 35 (MA); H49_Fam and H49_Rec need 12 (the 23 covered units are read pooled, because six airline units are too few to carry an airline stratum); analyses with fewer than 28 units (leave-one-category-out) are descriptive and carry no verdict.
- **α_P (reliability of Presence across providers):** Cronbach's α with the three providers as items and units as cases, on within-category centred ranks of P_m(b).
- **Reliability-corrected correlation:** ρ\*_X = ρ_w(P, X) / √(α_P · r_X), the correction for attenuation, used as a heterotrait-monotrait-type check of discriminance (Henseler, Ringle and Sarstedt 2015, *Journal of the Academy of Marketing Science* 43(1), 115–135; only the title and citation have been read (SSRN abstract page, 2026-12-03), so no threshold is taken from it. r1 (R13 B3a): the bound 0.85 is **this study's own pre-set redundancy bound**, a convention in the spirit of that literature, and a judgment, because MA and PA are related to Presence by theory; the paper says so. If the full text is read before the lock, its thresholds are quoted beside this bound and the bound does not change). r_MA from §4.4; r_PA = 1. Applying the correction to rank correlations is an approximation, stated in the paper.
- **Bootstrap:** units resampled within category, 10,000 resamples (seed 490020); ρ_w and α_P recomputed in each; MA1 is rebuilt from a respondent resample in each draw (respondents resampled within block), so its sampling error enters the interval (r1, R13 S11); the simulation of §8 holds r_MA at its point value and is therefore a little narrow. A resample with α_P × r_X ≤ 0 is dropped and counted; more than 1% dropped makes the test UNDETERMINED. Percentile 95% interval throughout the discriminant family; H49_Fam keeps v0.28's locked BCa rule because it applies that study's rule unchanged.
- **Permutation tests:** 10,000 draws; p = (hits + 1)/(draws + 1).

## 7. Hypotheses and verdict rules

Verdict words: **CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED.** Two families, each with its own verdict; every test is reported, failures included. No multiplicity correction for verdicts (each rule is fixed in advance, as in v0.40 §2); Holm-adjusted p values for the persona family are printed beside it for #64.

### 7.1 Data gates (checked before any statistic)

Any failure makes the tests that use the affected data UNDETERMINED, with the reason. **G1** MC_Complete ≥ 98% of calls answered after the re-run pass; a model below 90% in a condition leaves that condition's statistics (two-model panel; verdicts at most MARGINAL). **G2** P0 Presence defined for all 35 units (a unit never named still has P = 0). **G3** MA1 collected, at least 250 retained respondents per block, r_MA ≥ 0.70 (the lower of the two reliabilities of §4.4). **G4** α_P ≥ 0.80 (r1: at 0.50 an observed ρ_w of 0.64 already gives ρ\* of 0.90 or more; the review's figure for v0.40's α_P on the same units is 0.92 to 0.94). **G5** PA built by the frozen builder for all 35 units.

### 7.2 Discriminant family (PRIMARY): RQ1 to RQ3

| Tag | Statement | Verdict rule |
|---|---|---|
| **H49_Disc_MA** | Presence is distinct from Mental Availability. | UNDETERMINED if G3 or G4 fails (including MA1 not collected) or more than 1% of resamples are unusable. Else **CONFIRMED iff the upper bound of ρ\*_MA's 95% interval < 0.85 and AG_MA > 0; FALSIFIED iff the lower bound of that interval ≥ 0.85 or AG_MA is reversed; MARGINAL otherwise.** Primary reading on the 35 units. |
| **H49_Disc_PA** | Presence is distinct from Physical Availability. | as H49_Disc_MA with PA (r_PA = 1; G5 in place of G3); **primary reading on the 28 non-branchless units** (all 35 as S-All35) |

**AG_X (provider agreement against outside correlation; r0 called it CF_X).** AG_X = the mean over the three provider pairs of ρ_w(P_i, P_j) minus the mean over providers of |ρ_w(P_m, X)|. It holds when AG_X > 0 at the point value. It is reversed only when the upper bound of AG_X's bootstrap 95% interval is below zero: Presence then agrees with an outside measure more than with itself across providers. It is a reliability comparison, since three providers answering the same probes are closer to parallel forms than to different methods (§3.6), and a difference of 0.001 can no longer turn a verdict.

**Family verdict.** FALSIFIED if either is FALSIFIED; else UNDETERMINED if either is UNDETERMINED; else CONFIRMED if both are CONFIRMED; else MARGINAL.

**Why this rule and not the v0.29 rule.** v0.29 required |ρ| < 0.20 and p ≥ 0.05 against Amazon sales rank, a measure treated as unrelated. MA and PA are related to AI Presence by the framework itself (all three grow with brand size), so a near-zero correlation is not the prediction. The question is whether Presence is *redundant* with them: whether their correlation, corrected for the noise in both measures, approaches 1. The v0.28 bands (|ρ| < 0.50, 0.50 to 0.74, ≥ 0.74) and the v0.29-type cell are printed beside each verdict as readings S-v028 and S-v029, so #64 can read whichever rule it locks. r1 makes the rule symmetric: both directions use the interval against one bound (R13 B3c). §8 gives the verdict shares by simulation.

### 7.3 Discriminant family, SECONDARY

| Tag | Statement | Verdict rule |
|---|---|---|
| H49_Fam | Presence is distinct from BRAND familiarity (MA2), on the 23 covered units. | v0.28's locked bands on ρ_w: CONFIRMED iff \|ρ\| < 0.50; FALSIFIED iff \|ρ\| ≥ 0.74; MARGINAL otherwise (v0.28's "PARTIAL"); UNDETERMINED if n < 12 or the BCa interval spans all three bands (v0.28 rule; 10,000 resamples, seed 490030). |
| H49_Rec | Presence is distinct from BRAND recognition d′. | as H49_Fam |
| H49_Joint (r1, R13 S1) | Presence is not redundant with MA1, PA and market share taken together. | R² of Presence's centred ranks on the centred ranks of MA1, PA (28-unit reading) and market share, divided by α_P (`v49_rules.joint_r2`), bootstrap 95% interval (seed 490035). CONFIRMED iff the upper bound < 0.72 (0.85 squared, the same bound on the variance scale); FALSIFIED iff the lower bound ≥ 0.72; UNDETERMINED if G3, G4 or G5 fails; MARGINAL otherwise. The paper names the units that carry the unexplained part (on v0.40's data, per the review, Ally, Charles Schwab and Capital One sit far above their share; Citi, Morgan Stanley and Wells Fargo far below). |

**Two scales (r1, R13 S12).** H49_Fam and H49_Rec keep v0.28's locked bands on the raw ρ_w because they extend that study; H49_Disc_* corrects for noise and reads the corrected value against 0.85. A raw correlation of 0.60 with familiarity is MARGINAL by the bands, while the same raw value with MA1 can give a corrected value whose interval sits below 0.85. The paper prints H49_Fam under the primary rule too, so a reader sees one scale.

### 7.4 Persona family (PRIMARY in design; exploratory until the floors have a simulated basis, §8): RQ4 and RQ5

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

Set overlap as in the outside audit: per (model, probe), Jaccard of the named sets between two P0 runs and between a P0 run and the matched persona run, and the difference. Per persona and tier: mean change in Presence, signed (do tight-budget personas shift mentions toward challengers?). ρ_w(R, MA1) and ρ_w(R, PA), Ranking against both outside measures (r1, R13 S3). ρ_w(XS, market share). MPen and NS against Presence. Per-provider ρ_w(P_m, MA1) and ρ_w(P_m, PA). Partial ρ_w(P, MA1) and ρ_w(P, PA) controlling for market share. P0 Presence against v0.40's November Presence on the same 32 probes (Fable 5.2 and Argon are the same models; GPT-6.2 Astra replaces GPT-6 Astra), read per provider, because P0 is a re-acquisition on two of three models and every number taken from v0.40 (α_P, §8) rests on the earlier OpenAI model (r1, R13 S7). C\* from the P0 answers with the locked v1.8 kernel if its inputs map onto this design (**OPEN**).

## 8. Precision, stated in advance (r1: by simulation)

r0 gave a Fisher's z illustration with α_P fixed. The review (R13, B3) showed that the real bootstrap, which recomputes α_P in each resample and resamples within categories of 10 and 25 units, is wider than that table assumed. r1 replaces the table with simulated verdict shares from the real rule and the real bootstrap (`v49_rules.py`, run by `simulate_v49_rules.py`; full output in `simulate_v49_rules_out.txt`, seed 490400, 300 replicates per cell, 1,000 resamples each, so a share is good to about ±0.03).

**What the simulation is.** Synthetic data only; no v0.40 answer file, registry or survey file was opened. The one anchor from real data is a figure the review published: α_P of 0.92 to 0.94 on the 35 units, which the simulation matches with a mean inter-provider rank correlation of 0.80. τ is the true corrected correlation between Presence and the outside measure, the quantity the rule estimates; an observed ρ_w is about τ × √(α_P × r_X), so a τ of 0.7 shows up as an observed ρ_w near 0.65 at r_X = 0.95. The respondent sampling of MA1 is not simulated beyond r_X, so the intervals are a little narrow (§6).

**Verdict shares, MA reading (35 units; r_MA = 0.95).** The last column is r0's rule, for comparison.

| True τ | CONFIRMED | MARGINAL | FALSIFIED | UNDETERMINED | r0 rule: FALSIFIED |
|---|---|---|---|---|---|
| 0.3 | 0.96 | 0.02 | 0.00 | 0.02 | 0.00 |
| 0.5 | 0.74 | 0.24 | 0.00 | 0.02 | 0.00 |
| 0.7 | 0.27 | 0.71 | 0.00 | 0.02 | 0.03 |
| 0.8 | 0.08 | 0.91 | 0.00 | 0.01 | 0.12 |
| 0.9 | 0.00 | 0.93 | 0.05 | 0.02 | 0.50 |
| 1.0 (redundant) | 0.00 | 0.31 | 0.68 | 0.01 | 0.97 |

**PA reading (28 units; r_PA = 1.00).**

| True τ | CONFIRMED | MARGINAL | FALSIFIED | UNDETERMINED | r0 rule: FALSIFIED |
|---|---|---|---|---|---|
| 0.3 | 0.92 | 0.05 | 0.00 | 0.03 | 0.00 |
| 0.5 | 0.71 | 0.24 | 0.00 | 0.04 | 0.01 |
| 0.7 | 0.29 | 0.68 | 0.00 | 0.04 | 0.04 |
| 0.8 | 0.09 | 0.87 | 0.00 | 0.04 | 0.19 |
| 0.9 | 0.00 | 0.91 | 0.06 | 0.04 | 0.59 |
| 1.0 (redundant) | 0.00 | 0.26 | 0.72 | 0.02 | 1.00 |

Other cells (in the output file): MA with r_MA = 0.85 (the lower CEP-split value) gives CONFIRMED 0.63 at τ = 0.5, 0.19 at 0.7, and FALSIFIED 0.32 at τ = 1.0. PA on all 35 units (r = 1.00): CONFIRMED 0.85 at τ = 0.5, 0.35 at 0.7, FALSIFIED 0.90 at τ = 1.0. With 70 units (two added categories, r = 0.95): CONFIRMED 0.99 at τ = 0.5, 0.65 at 0.7, 0.21 at 0.8; FALSIFIED 0.83 at τ = 1.0.

**Reading.**

1. **False positives.** The rule calls CONFIRMED when the truth is 0.9 or 1.0 in at most 1% of replicates in every design simulated. The cost of that safety is that CONFIRMED needs a true τ of about 0.5 or lower at 35 units: 0.74 at τ = 0.5, and 0.27 at 0.7.
2. **The expected case is MARGINAL.** The review found Presence tracks market share at ρ_w of 0.64 to 0.67 on v0.40's data, and MA is expected to track share. At τ = 0.7 the study ends MARGINAL 71% of the time. With 35 units, the study delivers an estimate with an honest interval; a clean CONFIRMED needs a lower true correlation than the framework itself predicts.
3. **FALSIFIED is rare by design.** Near-total redundancy (τ = 1.0) gives FALSIFIED 68% (MA) or 72% (PA, 28 units) and MARGINAL for most of the rest. r0's point rule called FALSIFIED 50% of the time at τ = 0.9, on noise.
4. **More units help.** 70 units lift CONFIRMED at τ = 0.7 from 0.27 to 0.65 (choice 14).
5. **UNDETERMINED (2% to 4%)** comes from gate G4 (α_P < 0.80) in replicates where the three providers happen to agree less.

**Persona family.** Per unit, model and condition, 30 answers; at a naming rate of 0.5 one cell's standard error is about 0.09, and a persona-versus-baseline difference averaged over three models about 0.07 to 0.08. The excess-shift statistic subtracts the permutation null's mean, so this noise does not count as a persona effect. **Before the lock**, a simulation in the manner of v1.26 §5 (parametric bootstrap of v0.40's generic-probe answers, persona effects injected by tier) sets the expected verdict shares for no effect, an effect only for challengers, and an effect only at the ceiling, and gives the three floors of §7.4 a basis (**OPEN**; seed 490300). That step opens v0.40's generic-probe answers and is recorded in DEVIATIONS Entry 0 when it runs. The gate "fewer than 10 unit-model pairs with a defined RS" is rechecked under the r1 coding rule in the same step.

## 9. Analysis plan

1. Parity gates (§9.1). 2. Code the raw answers with v0.40's coder. 3. Data gates G1 to G5. 4. Build PA (frozen builder) and MA1 (survey file, exclusions, MMS, r_MA) and join MA2. 5. Compute §6's measures, then the verdicts of §7 in the order of the tables. 6. Write `outputs/v049_verdicts.json` and `outputs/v049_unit_table.csv` (per unit: P, P_m, R, PA, MA1, MPen, NS, MA2, tier, share, XS, RS).

**9.1 Parity gates (before any v0.49 statistic).** **D-P0:** the imported coder has the SHA-256 of v0.40's lock manifest. **D-P1:** the coder, run on v0.40's recorded answers, reproduces v0.40's coded mention table for the current units exactly. It is run with the ambiguity switch as v0.40 set it (all bare aliases excluded); the primary scoring then applies the category-scoped switch of §3.1, and the per-unit difference is written to the unit table. **D-P2:** every P0 prompt sent equals v0.40's probe file byte for byte; every persona prompt equals `probes_v0_49.jsonl`. A failed gate stops scoring; the fix is logged in `anchor/DEVIATIONS.md` first.

**9.2 Exactly once.** `score_v0_49.py --run` refuses unless the lock tag is on origin and the anchor is recorded, and refuses if `outputs/SCORED_ONCE_v0_49.json` or the verdict file exists; it writes the SCORED_ONCE record (commit, start time, SHA-256 of the raw, survey and PA files) before any statistic. A crash after that is a DEVIATIONS entry, never a silent re-run.

**9.3 Blindness.** The AI answers, the survey responses and the PA counts are joined only inside the one scoring run.

## 10. Sensitivities (reported; never change a verdict)

S1 leaders by T2 (top four by share); S2 banks without the D4 brokerage and wealth holders (T3); S3 S-All35 (H49_Disc_PA on all 35 units, §3.4); S4 v0.40's exclusion of bare aliases (the r0 primary rule; the roles are reversed in r1, §3.1); S5 leave-one-category-out for every ρ_w; S6 uncentred Spearman ρ; S7 MPen in place of MMS; S8 PA secondaries (departures; offices); S9 Presence from the 6 generic probes only (the persona block's base, and the companion check for footprint cues: 5 of the 16 category probes cue footprint, one asks for the branch and ATM leader and four are region probes, which pushes ρ_w(P, PA) up); S10 exclusions of §4.3 relaxed (all completed responses); S-v028 and S-v029 readings (§7.2); **S-COI** every bank result and both discriminant verdicts also without TD Bank (34 units), and without TD Bank, Chase and American Express (32 units; Chase is one of four bank leaders, so its removal also changes the tier tests; §13); **S-rPA** ρ\* at r_PA = 0.9 and 0.8. A verdict that differs under a sensitivity is listed beside it.

## 11. Collection, cost and timing

### 11.1 Cost of model calls and hard cap

**Prices** (US$ per 1M tokens, read 2026-12-03 in v1.26 §6.1; Fable's batch price from the program's list of Nov 10): Claude Fable 5.2 8 / 40 standard, 4 / 20 batch; GPT-6.2 Astra 8 / 40; Gemini 4 Argon 4 / 20 (from Dec 1). Search fees $10 per 1,000 (Anthropic, OpenAI), Google grounding $14 per 1,000 queries (Nov 10 list). All re-read at the lock.

**Usage:** v0.40's recorded current-arm usage on its 32 recommendation probes (`v40_raw.jsonl` at tag `v0.40-acquisition-locked`, SHA-256 `c43535e3…947f`; 96 search-off and 32 search-on records per model), re-priced. **Central** = mean per-call cost × calls. **High** = 90th percentile per-call cost × calls × 1.10 for re-sends; GPT-6.2 Astra has no record, so it uses GPT-6 Astra's tokens and doubles them in the high case (v1.26's rule). **Worst** = every call at the 16,384-token cap. Script `prereg/cost_v0_49.py`, output `prereg/cost_v0_49.json`.

| Design | Calls | Central | High | Worst (all at cap) |
|---|---|---|---|---|
| **MAIN** (P0 + Q0 + personas, search off) | 1,380 | **$25.64** | **$49.05** | $604.40 |
| + OPT_CEP (choice 4) | 420 | $7.80 | $14.93 | $183.95 |
| + OPT_S1 (choice 5) | 96 | $13.59 | $28.15 | $42.05 before search fees |
| MAIN + OPT_CEP (recommended with the survey) | 1,800 | $33.44 | $63.98 | |
| All three | 1,896 | $47.03 | $92.13 | |

Per model, MAIN: Fable 5.2 $7.93 / $11.20; GPT-6.2 Astra $7.91 / $24.78; Argon $9.80 / $13.07. No coding cost (deterministic coder). The Fable batches are split in 4 of at most 115 requests (worst case $37.78 each), so that no single batch alone fails the guard's cap check. The pre-lock length check (§5.6) adds about $0.67 central and $1.28 high, counted against the $100. The cost file records a repository-relative input label and no local path (R13 S8). **Hard cap $100** for all v0.49 calls including re-sends; before each request the guard adds that request's worst case to the recorded spend and the requests in flight and does not send it past $100; at **$80** recorded spend the collection pauses for Pablo. The recommended design's high estimate leaves $36.02 under the cap; all three options together pass the $80 pause at the high estimate, which is one reason OPT_S1 is not recommended.

**Trade-off stated.** One flagship per provider; five runs instead of three (adds about $9 central); personas only on the generic probes; no legacy panel (retired). If Argon now bills thinking tokens at S0 (v0.40 recorded none), the cost runs above the estimate; the guard holds the cap.

### 11.2 Timing and the one-collection rule

- **Lock** [proposed]: for the recommended design (with the survey) **Fri 2027-01-29 at the earliest**, and only when §16 is closed, the board's determination and the frozen survey exist, and a later revision says it is lock-eligible; the date depends on the board's calendar. Fri 2027-01-08 (the Phase 3 synthesis draft's date for #63) applies only if choice 3 is no. From January 2027 the pre-registration goes to OSF Registries and the data to Zenodo (program rule of Nov 25, 2026).
- **One paid collection on the Mac at a time.** `acquire_v0_49.py --collect` refuses while any other `acquire_v*.py --collect` runs, and until t6's completion record exists.
- **Window** [proposed]: **Mon 2027-02-15 00:00 UTC to Fri 2027-03-05 23:59 UTC**, after t6's collection (Feb 12, 2027 in the program record); fallback Mon 2027-03-08 to Fri 2027-03-19. AI collection takes about one day (Fable's batches can take up to a day to return). The survey is fielded inside the same window, within 7 days of the AI collection's first call (concurrency rule for MA1 and P). **If the board's determination arrives late** (decided now): the AI collection waits until the survey can start inside that 7-day window; past the fallback window, a DEVIATIONS entry before the first AI call either drops the survey (H49_Disc_MA UNDETERMINED) or relaxes the concurrency rule, and the choice is Pablo's.
- **After:** scoring once, then paper (academic register) and brief or report (managerial register), in time for the validated-release milestone of 4/23/2027.

## 12. Data the program does not have yet, and what it needs from Pablo

1. **Mental Availability on CEPs: not held; must be collected.** The program has no human data linking brands to buying situations for any category (its CEP work, Coverage, is on AI answers only), and no licensed tracker (such as YouGov BrandIndex) is in place. Collecting MA1 needs from Pablo: (a) the go (choice 3); (b) approval of the participant spend, paid by him as in v1.11 Paper B: about $1,440 to $1,543 at the assumptions of §4.5, plus a soft launch of about $64 to $69, final figure set after the soft launch; (c) the Prolific account type: the 33.3̅% academic fee needs an institutional email and an Academia account, otherwise the 42.857% corporate fee applies; (d) the review board: which IRB reviews the protocol (his academic institution's, if it reviews faculty studies, or an independent board), with him as investigator; time and cost unknown; (e) who publishes the Prolific study and the form (v1.11 Paper B's precedent: Pablo runs its form in his own account). Each of (a) to (e) needs Pablo's explicit yes; silence means no survey. The ethics application is Pablo's act as investigator, which is his time and not a runner step. No step asks Pablo to check or code anything by hand.
2. **MA2 (BRAND familiarity and d′): held**, free, 23 of 35 units; nothing needed.
3. **Physical Availability: no purchase.** BTS T-100 and the FDIC Summary of Deposits are public and already read by v0.40's builder; the runner writes and freezes `build_pa_v0_49.py`. For consumer-goods categories, the only PA source considered (Amazon sales rank through a licensed Keepa account) is not approved and is not used.
4. **Convergent anchor:** none added (Google Trends would need v0.43's paid pulls).

## 13. Declarations

**Conflict of interest.** The author is Director, Corporate Brand Creative and Governance at Samsung Electronics America. This study re-acquires measurements against a brand registry fixed in an earlier phase (v0.40); it performs no new brand selection, and the registry carries its source-phase conflict-of-interest handling forward unchanged. Three items of record apply. (1) Samsung does not compete in US airlines or US retail banking; banking has an adjacency through Samsung Wallet, which the source phase disclosed and which is disclosed here. (2) A screen recorded in v0.62 DEVIATIONS Entry 0, Part F (November 11, 2026), found agency work by Cheil Worldwide, a Samsung affiliate, or by Iris, the Cheil-owned agency, for five brands of other registries (Chevrolet, BMW, Bentley, Jack Daniel's and Eucerin); every brand of the frozen v0.40 registry was screened against them on November 12, 2026, and none matched (v0.40 DEVIATIONS Entry 0). (3) A screen recorded in Arm A's DEVIATIONS Entry 0, Part E (added November 24, 2026), read the names of the holders in the frozen v0.40 registry and found three bank units with a recorded tie to Samsung Electronics America. Its record, carried here with its handling: TD Bank, "Commercial lender tie. TD Bank, N.A. issues and services the "Samsung Financing Program Account" for Samsung Electronics America", handling "Flagged. Kept in every analysis and added to S-COI (`params_arm_a.COI_FLAGGED` adds BR-00473): every bank result is also reported without TD Bank, as for the Cheil/Iris brands."; Chase, "Wallet-level tie: Chase Pay and Samsung Pay link-up announced 27 July 2018; current status not verified.", handling "Disclosed, not flagged."; American Express, "Wallet-level tie: Samsung Pay accepted on the American Express network.", handling "Disclosed, not flagged." The limit of that screen, in its words: relationships through Harman or Samsung SDS were not searched, and the airline and B2B software brands were not covered by the web check. (The quotation marks follow the review's extract of that record; the wording is checked against the record itself before the lock.) This study therefore reports every bank result and both discriminant verdicts also without TD Bank (34 units; sensitivity S-COI) and, because Chase is one of four bank leaders, also without TD Bank, Chase and American Express (32 units). It cites the v0.40 DEVIATIONS entry that closes the gap that no v0.40 entry carries these ties (**OPEN**). That screen compared names; this study's DEVIATIONS Entry 0 runs the v0.62 Part F method for the 35 units before the lock: ownership; the Cheil network (Cheil, Iris, McKinney, Barbarian); Samsung Pay and Wallet partners; Samsung financing; Harman and Samsung SDS (the two kinds Part E did not search); and supply or device deals with airlines. Agency accounts change and are not fully public, so this screen is not exhaustive. The outside measures (BTS and FDIC data, the BRAND database and, if fielded, the survey and its platform) are screened in the same entry before use. Acquisition, coding, and scoring are fully automated against the locked registry; this pre-registration is locked and deposited before any v0.49 call or survey response; and the author's affiliation played no role in registry construction, acquisition, scoring, or the resulting verdicts. Samsung Electronics had no role in the design, conduct, analysis, or reporting of this work.

(Text of the locked v1.26 pre-registration's §10 paragraph (tag `v1.26-prereg-r1`) with study-specific changes, listed in `CHANGES_r0_to_r1.md`: the automotive, headphones, Tesla and Hyundai sentences are removed because no such unit is here; the agency sentence is rewritten for this registry; the items of record are three and the third is Arm A Part E; one sentence adds the Part F method run for the 35 units; one adds the screen of the outside measures; "against the locked registries" reads "against the locked registry"; "before any v1.26 call" reads "before any v0.49 call or survey response". The first sentence, the non-exhaustive caveat and the last sentence are unchanged. The ties named in CLAUDE.md and v0.62 Part F belong to the omnibus registries, which this study does not use; the Arm A Part E record does apply.)

**Funding.** Self-funded. Survey participants, if the survey is fielded, are paid by the author.

**Ethics.** Without the survey: not applicable; no human subjects (public model APIs, public official data, a published de-identified norms dataset). With the survey: human-subjects research, fielded only after an institutional review board's determination; consent on the first page; no name or email collected; Prolific IDs replaced by codes before analysis; data deposited without IDs; the full consent and data-handling terms are in §4.7.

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
| 5. Data as it stood | Met: v0.40's registry and files by SHA-256; every answer saved as returned; PA from fixed vintages; survey file frozen at close | §0, §3.4, §9 |
| 6. Stability before fit | Met: no threshold tuned on new data; reliabilities enter by a fixed formula. v0.40's old answers were looked at for r1 by review R13 (Presence by unit and provider, α_P, and its correlation with market share; no PA count was correlated with Presence), and the coding rule and gate G4 were set with that in view; recorded in DEVIATIONS Entry 0 | §6, §7 |
| 7. A baseline for reversion | Not applicable: no ranked group is followed over time; the persona tests use a re-asking null | §7.4 |

## 15. Limitations

1. Two US categories, English, 35 units: the precision of §8 limits what can be confirmed.
2. MA1 comes from an online panel, so it does not represent US category buyers as a probability sample would.
3. The 14 CEPs per category and the pick-any grid are this program's operationalization of Romaniuk's method.
4. PA_bank misses digital availability (§3.4); PA_air counts airports, not frequency or capacity.
5. The BRAND norms are two to three years older than the answers.
6. Four persona sentences, placed in the user turn; a system-prompt or memory placement, other personas and search on are untested.
7. Seven leaders: the tier test rests on a small group.
8. GPT-6.2 Astra's cost has no recorded usage (proxy, doubled in the high case).
9. The correction for attenuation is applied to rank correlations, an approximation.
10. API answers, not consumer apps (the open limitation agreed on Nov 11 from the literature check, item D).
11. A national sample links regional banks (M&T, Huntington, Regions, Pinnacle) mostly where they have branches, so MA1 and PA are strongly collinear among banks; the two legs are not two independent tests there (r1, R13 B5.6).
12. The study has no convergent measure of its own and does not complete a multitrait-multimethod matrix (§3.6).
13. Persona confounds: life stage with occupation, budget with the need probes, and the sentence placed in the user turn only (§5.2).
14. PA measures the presence part of Physical Availability only, and r_PA = 1 is a convention (S-rPA reports 0.9 and 0.8).
15. MA1's reliability is bounded by two splits (§4.4); neither captures day-to-day change.

## 16. Open items before the lock

Closed in r1: the precision table redone by simulation with the real bootstrap (§8; synthetic data, so v0.40's own α_P is used only as the review published it); the verdict rule made symmetric and G3 and G4 raised (§7); the COI text rewritten (§13).

1. Study id v0.49 re-checked (no tag, no `osf/v49` history); both roadmap files updated in the lock commit.
2. Models re-read on the vendors' pages (§5.1); cost re-estimated if a model or price changed.
3. Choices 1 to 19 answered; the survey, the spend, the account type and the review route each need an explicit yes.
4. If choice 3 is yes: the 28 CEP sentences (§4.1), the instrument, the display-name table (§4.3a), the attention checks and the consent text (§4.7) frozen; the pick-any format and the MA definitions checked against the book (Romaniuk 2023, ch. 5); the board's determination recorded; Prolific's screen-out policy read; soft launch run and the budget fixed.
5. `build_pa_v0_49.py` written and frozen; T-100 months fixed; PA counts produced only inside scoring.
6. The persona simulation that gives the persona floors a basis (§8); the persona tier tests stay exploratory until then.
7. Henseler, Ringle and Sarstedt (2015) read in full, only to quote its thresholds beside the 0.85 bound.
8. MA2 join table frozen (§3.5).
9. DEVIATIONS Entry 0 completed: the COI screen by the v0.62 Part F method for the 35 units (§13), the screen of the outside measures, whether v1.11 Paper B had an ethics determination, and the v0.40 entry that closes the Part E gap.
10. Kit: `build_probes_v0_49.py`, `probes_v0_49.jsonl`, `acquire_v0_49.py` (guard, journal, re-run pass, window, one-collection check, 4 Fable batches), `score_v0_49.py` (imports `v49_rules.py`; the H49_Joint bootstrap and the persona statistics still to be written, with tests on synthetic data), a dry run on fake providers with every socket blocked, and the lock manifest.
11. Coordination with #64 settled (choice 18) before either locks.
12. The pre-lock length check (§5.6) run, if choice 17 is yes.
13. Kit source of v0.40's coder, probes and registry: by tag and hash (the branch has no `osf/v40`); the ref named in the kit.

## 17. Files (branch `mapa-discriminant-prereg`)

Under `osf/v49/prereg/`: this draft (`PRE_REGISTRATION_v0_49_DRAFT_r1.md`; r0 beside it, unchanged); `CHANGES_r0_to_r1.md`; `cost_v0_49.py` and `cost_v0_49.json` (recomputed for 1,380 calls, with a repository-relative input label); `v49_rules.py` (the §6 and §7.2 statistics and verdict rule), `test_v49_rules.py` (17 tests, synthetic data), `simulate_v49_rules.py` and its output `simulate_v49_rules_out.txt` (§8). `osf/v49/DEVIATIONS.md` holds Entry 0. Everything in §16 item 10 not listed here is to come.

## Summary for Pablo (three lines)

- **What it tests:** whether AI Presence is distinct from Mental Availability (a CEP survey of US category buyers) and from Physical Availability (airports served, counties with branches) on v0.40's 35 airline and bank units, and whether a buyer persona moves Presence and Ranking, more for challengers than for leaders. Expect MARGINAL as the most likely verdict (§8).
- **What it costs:** model calls $25.64 central, $49.05 high (1,380 calls; $33.44 / $63.98 with the CEP arm), under the $100 cap; the survey, if you approve it, about $1,440 to $1,543 in participant pay and fees (a range until the soft launch), plus a board's determination.
- **When it could run:** lock Jan 29, 2027 at the earliest with the survey (Jan 8 without); collection Feb 15 to Mar 5, 2027, after t6; paper before the Apr 23, 2027 milestone; the persona module moves no date. r1 is not lock-eligible until §16 is closed.
