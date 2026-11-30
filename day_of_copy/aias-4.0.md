# Day-of copy: AIAS 4.0 (Grounding in line, Sentiment as the fallback)

Written Mon 2026-11-30 (runner, BOOST 2 item e) before any t5 answer, any v1.22 Stage 1 output or any AIAS 4.0 statistic exists. Nothing here is a result: every value is a placeholder in braces, filled on the day from `osf/aias_4_0/outputs/aias_4_0_values.json` (`papers/aias_4_0/datalock_aias4.py`, branch `aias-4.0-draft`). Copy lines start with `>`; each passed `voice_check.py` with 0 HARD (see `voice_check_output.txt`). Section 9 is the managerial wording for every verdict word, the gap the 4.0 rehearsal found (runbook §4, item 1: the report prints verdict words where its own rule says it shouldn't).

## Contents

1. Sources and outcome classes
2. Selection key (outcome to blocks)
3. Placeholders
4. Grounding, class A: a fourth separate reading
5. Grounding, class B: some overlap (three variants)
6. Grounding, class C: drafting pauses
7. Grounding, class U: the joint test couldn't be settled
8. If Grounding's gate isn't PASS: the Sentiment path, or no part
9. Managerial wording for every verdict word
10. Keeps-up copy, page by page
11. Open calls for Pablo

## 1. Sources and outcome classes

- **Release classes A, B, C, U** (computed top to bottom: C, U, B, A), the locked HEADLINE and REPORT_HEADLINE, and W1 to W11: pre-registration §6, `osf/aias_4_0/prereg/PRE_REGISTRATION_aias_4_0.md` at tag `aias-4-0-prereg-r1` (`fffb9f8`, locked Sun 2026-11-29, 10:30 pm CT; branch `aias-4.0-prereg`).
- **Governing verdicts:** G1 GB, v1.22's completion rule (§3.5 at tag `v1.22-prereg-r1`: PASS, FAIL, MARGINAL, UNDETERMINED); the text runs only if GB = PASS (§1.4). G2 H4_G_Joint (§5.2). G3 H4_G_Cov_U4 (§5.3). G4 the Preview's descriptive Grounding rows (§5.4). G5 AIAS 3.0's class (§5.5). G6 the calibration (NO COMPOSITE or CANDIDATE COMPOSITE; sets W1 only).
- **Fallback:** §1.4 (GB not PASS: the 4.0 text is never run; the slot goes to the next part that passes under its own release pre-registration). Sentiment's gate: v1.21 §8 at tag `v1.21-prereg-r1` (PASS, FAIL, MARGINAL, UNDETERMINED, and the binding pre-check). The Sentiment wording: `papers/aias_4_0/tokens_aias4.py` `PARTS["sentiment"]` and `papers/aias_4_0/SENTIMENT_SWITCH_NOTES.md` (unlocked working notes), branch `aias-4.0-draft`.
- **Retest words** (HB2, v0.45's Grounding leg): v0.45 §2.6 at tag `v0.45-prereg-r1` (CONFIRMED, PARTIAL, FALSIFIED, UNDETERMINED).
- **Rehearsal:** `rehearsal/RUNBOOK_aias_4.0.md`, branch `rehearsal-aias-4.0` (class A and U scenarios; the copy gaps of §4).

Reachable on the day (known facts, no result read): U4 was counted at 32 brands in five categories with three categories at exactly 5 (§5.1), so U stays possible if one brand drops; the only locked reading of the Grounding and Coverage pair is MARGINAL (§6.2's note), so B is a likely class even with G2 CONFIRMED. A, B, C and U are all reachable.

## 2. Selection key

| GB (v1.22) | v1.21 gate | Release outcome | Blocks |
|---|---|---|---|
| PASS | any | C: G2 FALSIFIED, G3 FALSIFIED, or a G4 row at 0.50 or above | none public: A4-C (internal) |
| PASS | any | U: G2 UNDETERMINED | A4-U-sum, A4-U-lead, A4-W10, A4-W6 (by HB2), A4-W1, A4-W4, A4-W11, keeps-up A4-K-*-G (U lines) |
| PASS | any | B: G3 MARGINAL (G2 CONFIRMED) | A4-Bc-sum, A4-Bc-lead, then as U, keeps-up A4-K-*-G (B lines) |
| PASS | any | B: G3 UNDETERMINED (G2 CONFIRMED) | A4-Bu-sum, A4-Bu-lead, then as U, keeps-up A4-K-*-G (B lines) |
| PASS | any | B: G2 MARGINAL | A4-Bj-sum, A4-Bj-lead, then as U, keeps-up A4-K-*-G (B lines) |
| PASS | any | A: G2 CONFIRMED and G3 CONFIRMED | A4-A-sum, A4-A-lead, then as U, keeps-up A4-K-*-G (A lines) |
| FAIL, MARGINAL or UNDETERMINED | PASS, pre-check passed, own release pre-registration locked | Sentiment release, class S-A, S-B or S-U | A4-S-*-sum, A4-S-*-lead, A4-S-W10, keeps-up A4-K-*-S |
| FAIL, MARGINAL or UNDETERMINED | FAIL, MARGINAL or UNDETERMINED (or pre-check FALSIFIED) | no part for 4.0 now | A4-N (internal), keeps-up A4-K-Meth-N only |

Where G2 and G3 both point to B, use the variant of the leg that is MARGINAL; if both are, use A4-Bj and add the Coverage clause from 9.3.

## 3. Placeholders

`{n_u4}` brands rated on all four scores; `{r_adj}` H4_G_Joint's R_adj; `{rho_g_cov}` H4_G_Cov_U4's ρ_w; `{rho_g_p}`, `{rho_g_c}` the secondary pairs; `{cause_plain}` the U cause in plain words (for example "only {n_u4} brands are rated on all four scores, and the test needs 30 in at least three categories"); `{composite_plain}` A4-W1-none or A4-W1-cand; `{candidate}` the selected candidate in plain words; `{rho_hb2}`, `{n_hb2}` Grounding's three-week retest; `{month}` month of publication; `{pred_date}` the v0.43 amendment's deposit date; `{cov_class_line}` AIAS 3.0's published headline (W11); `{word_g_p}`, `{word_g_c}` plain words for the pair verdicts (9.4); `{g4_part}`, `{g4_rho}` a Preview row; `{g_partners}`, `{g_stat}` what class B names and its figure; `{s_partners}`, `{s_stat}`, `{s_partner}`, `{s_rho}` the same for Sentiment; `{s_structure_clause}` the Sentiment class in a clause (S-A "and on the newest models it stayed separate from the other three scores ({n_u4} brands)"; S-B "though it overlapped partly with {s_partners} ({s_stat})"; S-U "and whether it adds to the other three together couldn't be determined"); `{part}` Grounding or Sentiment; `{report_title}` the report title (Grounding: "Named, and Resting on Whose Pages"; Sentiment: "Named, and in What Tone", from `tokens_aias4.py`); `{g_floor}` Grounding's rating floor as the paper states it; `{s_rule_plain}` Sentiment's rating rule in plain words.

## 4. Grounding, class A

**A4-A-sum**

> AIAS 4.0 adds a fourth score, Grounding: how often AI answers that search the web rest on a brand’s own website, read separately from the other three.

**A4-A-lead**

> AIAS 4.0 adds Grounding to the score: how often AI answers that search the web for a category rest on a brand’s own website. Its first test came out marginal, and a rule we fixed in advance completed it on a second round of answers three weeks later, which showed it separate from Presence and Consistency. On the {n_u4} brands rated on all four scores it stayed separate from Coverage too, and it added to the three published scores taken together. {composite_plain}

## 5. Grounding, class B

**A4-Bc-sum** (G3 MARGINAL: the Coverage pair)

> AIAS 4.0 adds a fourth score, Grounding, how often AI answers that search rest on a brand’s own site; it overlaps partly with Coverage ({rho_g_cov}).

**A4-Bc-lead**

> AIAS 4.0 adds Grounding to the score: how often AI answers that search the web for a category rest on a brand’s own website. Its first test came out marginal, and a rule we fixed in advance completed it on a second round of answers three weeks later. On the {n_u4} brands rated on all four scores it added to the other three taken together, though it moved partly with Coverage ({rho_g_cov}), so we report that overlap beside it. {composite_plain}

**A4-Bu-sum** (G3 UNDETERMINED: the Coverage pair couldn't be settled)

> AIAS 4.0 adds a fourth score, Grounding, how often AI answers that search rest on a brand’s own site; how far it overlaps Coverage isn’t settled yet.

**A4-Bu-lead**

> AIAS 4.0 adds Grounding to the score: how often AI answers that search the web for a category rest on a brand’s own website. Its first test came out marginal, and a rule we fixed in advance completed it on a second round of answers three weeks later. It added to Presence, Consistency and Coverage taken together ({n_u4} brands), while its link to Coverage alone couldn’t be settled on so few brands, so we report it with that question open. {composite_plain}

**A4-Bj-sum** (G2 MARGINAL: the joint test)

> AIAS 4.0 adds a fourth score, Grounding, how often AI answers that search rest on a brand’s own site; it overlaps a little with the other three together.

**A4-Bj-lead**

> AIAS 4.0 adds Grounding to the score: how often AI answers that search the web for a category rest on a brand’s own website. Its first test came out marginal, and a rule we fixed in advance completed it on a second round of answers three weeks later. On the {n_u4} brands rated on all four scores it was only partly separate from Presence, Consistency and Coverage taken together ({r_adj}), so we report it with that overlap stated. {composite_plain}

## 6. Grounding, class C

**A4-C** (internal; not for the site)

> No public copy: under the pre-registration, drafting pauses at this result and Pablo decides the direction from a one-page options memo.

Options from §6.2: release Grounding with the overlap stated, hold 4.0 for t6, or return Grounding to redesign. No keeps-up page changes.

## 7. Grounding, class U

**A4-U-sum**

> AIAS 4.0 adds a fourth score, Grounding, how often AI answers that search rest on a brand’s own site; its overlap with the other three isn’t known yet.

**A4-U-lead**

> AIAS 4.0 adds Grounding to the score: how often AI answers that search the web for a category rest on a brand’s own website. Its first test came out marginal, and a rule we fixed in advance completed it on a second round of answers three weeks later, which showed it separate from Presence and Consistency. Whether it adds to the three published scores taken together couldn’t be determined, because {cause_plain}. {composite_plain}

## 8. If Grounding's gate isn't PASS

The locked 4.0 text is never run. Two outcomes follow (§1.4).

**Sentiment takes the slot** (v1.21 gate PASS, its pre-check passed, and a separate AIAS 4.0 (Sentiment) release pre-registration locked before its analyses). The classes are 4.0's, with "on answers its test had not seen" in place of "on a second round of answers" (SENTIMENT_SWITCH_NOTES, item 5). These lines are provisional until that pre-registration exists.

**A4-S-A-sum**

> AIAS 4.0 adds a fourth score, Sentiment: how favourably AI answers describe a brand next to the brands named beside it, judged by AI for now.

**A4-S-A-lead**

> AIAS 4.0 adds Sentiment to the score: how favourably AI answers describe a brand compared with the other brands named in the same answers. Our first Sentiment measure moved with Presence, so we redesigned it once, fixed the new measure in advance and tested it on answers its test had never seen, where it passed. On the {n_u4} brands rated on all four scores it stayed separate from Coverage and added to the three published scores taken together, and it stays provisional until people check the AI judges. {composite_plain}

**A4-S-B-lead** (some overlap; class B)

> AIAS 4.0 adds Sentiment to the score: how favourably AI answers describe a brand compared with the other brands named in the same answers. Our first Sentiment measure moved with Presence, so we redesigned it once, fixed the new measure in advance and tested it on answers its test had never seen, where it passed. On the {n_u4} brands rated on all four scores it was only partly separate from {s_partners} ({s_stat}), and it stays provisional until people check the AI judges. {composite_plain}

**A4-S-U-lead** (joint test undetermined; class U)

> AIAS 4.0 adds Sentiment to the score: how favourably AI answers describe a brand compared with the other brands named in the same answers. Our first Sentiment measure moved with Presence, so we redesigned it once, fixed the new measure in advance and tested it on answers its test had never seen, where it passed. Whether it adds to the three published scores taken together couldn’t be determined, because {cause_plain}, and it stays provisional until people check the AI judges. {composite_plain}

**A4-S-W10** (in every Sentiment sentence on separability)

> Sentiment is judged by AI models, and it stays provisional until people’s ratings check those judges.

**No part passes** (GB not PASS, and v1.21's gate not PASS or its pre-check FALSIFIED)

**A4-N** (internal; not for the site)

> No AIAS 4.0 now: neither remaining part has passed its gate, so the slot stays open for the next part that does, and Pablo decides from a one-page options memo.

## 9. Managerial wording for every verdict word

One sentence per word, for the report and the site; the paper keeps the words. Where a figure travels with the word, it goes in the brackets.

### 9.1 GB, Grounding's completed gate (v1.22 §3.5)

**A4-V-GB-PASS**

> Grounding’s first test came out marginal, and a rule we fixed in advance completed it on a second round of answers three weeks later, so it can join the score.

**A4-V-GB-MARGINAL**

> On a second round of answers Grounding still sat between our two bars, so it stays out of the score for now, and the next step is a decision we’ll record.

**A4-V-GB-FAIL**

> On a second round of answers Grounding failed a test we set in advance, so it stays out of the score.

**A4-V-GB-UNDETERMINED**

> A second round of answers couldn’t settle Grounding’s test, because too few brands had enough answers that searched the web, so it stays out of the score until a later round can settle it.

### 9.2 G2, H4_G_Joint (does Grounding add to the other three together?)

**A4-V-G2-CONFIRMED**

> Grounding tells you something that Presence, Consistency and Coverage together don’t ({r_adj}).

**A4-V-G2-MARGINAL**

> Grounding overlaps a little with Presence, Consistency and Coverage taken together ({r_adj}).

**A4-V-G2-FALSIFIED**

> Taken together, Presence, Consistency and Coverage already account for much of Grounding ({r_adj}), so we paused the release to decide what to do.

**A4-V-G2-UNDETERMINED**

> Too few brands are rated on all four scores to tell whether Grounding adds to the other three together ({n_u4} brands).

**A4-V-G2-precision** (printed beside the test in every class; choice 10)

> On this few brands, a test like this comes out partly or wholly overlapping about one time in four even when there is no overlap at all, so read the result with that in mind.

### 9.3 G3, H4_G_Cov_U4 (Grounding and Coverage)

**A4-V-G3-CONFIRMED**

> Grounding and Coverage read a brand separately ({rho_g_cov}).

**A4-V-G3-MARGINAL**

> Grounding moves partly with Coverage ({rho_g_cov}), so the two overlap a little, and we say so beside both scores.

**A4-V-G3-FALSIFIED**

> Grounding moves with Coverage ({rho_g_cov}), so we paused the release to decide what to do.

**A4-V-G3-UNDETERMINED**

> Too few brands are rated on both Grounding and Coverage to tell how far they overlap ({n_u4} brands).

### 9.4 The other pairs on the same brands (never set the class)

**A4-V-GP**

> Against Presence on the same brands, Grounding’s link was {rho_g_p}, which our bars read as {word_g_p}.

**A4-V-GC**

> Against Consistency on the same brands, Grounding’s link was {rho_g_c}, which our bars read as {word_g_c}.

Plain words for `{word_g_p}` and `{word_g_c}`: CONFIRMED "separate", MARGINAL "partly separate", FALSIFIED "overlapping", UNDETERMINED "too few brands to tell".

### 9.5 G4, the Preview's rows (descriptive there)

**A4-V-G4**

> In the AIAS 6.0 Preview, where Grounding was shown as a description only, its link to {g4_part} was {g4_rho}.

### 9.6 G5 and W11, AIAS 3.0's class carried

**A4-W11**

> Coverage keeps the reading AIAS 3.0 published: {cov_class_line}

### 9.7 G6, the calibration (W1)

**A4-W1-none**

> No combination of the four scores passed our tests, so they’re reported side by side.

**A4-W1-cand**

> The four scores are reported side by side: one way of combining them, {candidate}, passed our tests on one week of answers, and we won’t adopt it until a round that measures every part again confirms it.

### 9.8 HB2, Grounding over three weeks (W6; v0.45's Grounding leg)

**A4-W6-CONFIRMED**

> From one round of answers to the next, three weeks apart, brands kept their order on Grounding ({rho_hb2}, {n_hb2} brands); whether that holds over months is tested in the next round.

**A4-W6-PARTIAL**

> From one round of answers to the next, three weeks apart, brands partly kept their order on Grounding ({rho_hb2}, {n_hb2} brands); whether it holds over months is tested in the next round.

**A4-W6-FALSIFIED**

> From one round of answers to the next, three weeks apart, brands didn’t keep their order on Grounding ({rho_hb2}, {n_hb2} brands).

**A4-W6-UNDETERMINED**

> Too few brands were rated in both rounds to tell whether Grounding holds over three weeks ({n_hb2} brands).

### 9.9 W4, W7 and W10

**A4-W4**

> Whether Grounding predicts later changes in US search interest is registered in our prospective study (v0.43, {pred_date}), and its result is due no earlier than 12 March 2027, after this release.

**A4-W7**

> Grounding is now a published part of the score; we don’t call it validated yet, since its stability over months and its link to buyer behaviour haven’t been tested.

**A4-W10** (with every Grounding sentence on separability)

> Grounding’s first test came out marginal, with its link to Presence between our two bars and its reliability impossible to compute, and it was completed on a second round of answers by a rule fixed in advance.

### 9.10 Sentiment's gate (v1.21 §8), if the fallback is read

**A4-V-S-PASS**

> The redesigned Sentiment measure passed the test we fixed in advance, so it can join the score, provisional until people check the AI judges.

**A4-V-S-precheck**

> Before combining it with any other score, we checked the redesigned Sentiment against each one on the same brands, and it moved with {s_partner} ({s_rho}), so by our own rule it stays out of the score.

**A4-V-S-other**

> The redesigned Sentiment measure didn’t pass the test we fixed in advance, so it stays out of the score, and by the rule we set before the test there won’t be another redesign.

### 9.11 The class, in one line each (for a report's first page)

**A4-V-class-A**

> Four published scores, each a separate reading of a brand.

**A4-V-class-B**

> Four published scores, with one overlap we name beside the score it touches.

**A4-V-class-U**

> Four published scores; how far the newest one overlaps the other three together isn’t known yet.

Class C has no line: drafting pauses.

## 10. Keeps-up copy, page by page

The release moves one part from planned to published, so every page that counts the published scores changes in A, B and U. Class C and outcome N change no page except Methodology's status line for Grounding, which follows v1.22 Paper B's own publication. Lines are written for Grounding (suffix G) and Sentiment (suffix S). Each line gets a Claims Register row naming the AIAS 4.0 paper; the lines they replace are marked Cut.

**Home, AIAS section** (replaces AIAS 3.0's "Three parts are published ..." line)

A4-K-Home-G:

> We measure it with the AI Availability Score (AIAS). Four parts are published, each a score from 0 to 100 and reported on its own: Presence (does AI name the brand?), Consistency (how evenly do the AI models name it?), Coverage (in how many buying situations does AI name it?) and Grounding (when AI searches the web, does the answer rest on the brand’s own website?).

A4-K-Home-S:

> We measure it with the AI Availability Score (AIAS). Four parts are published, each a score from 0 to 100 and reported on its own: Presence (does AI name the brand?), Consistency (how evenly do the AI models name it?), Coverage (in how many buying situations does AI name it?) and Sentiment (how favourably does AI describe it next to the brands named with it?).

In class B, add the overlap to the new part's bracket: "..., which overlaps partly with Coverage" (Bc) or "..., which overlaps a little with the other three" (Bj); in Bu, add nothing.

**Home, a tile for the new part** (rule from the pre-registration's §4.2 for Grounding; v1.21 §3.3 for Sentiment)

A4-K-Tile-G:

> 0 to 100: the share of a brand’s search-on AI answers whose sources include its own website. Rated for brands with a recorded website that at least {g_floor} such answers name.

A4-K-Tile-S:

> 0 to 100: how favourably AI answers describe a brand next to the brands named beside it, judged by two AI models. Rated for brands that meet the measure’s rating rule ({s_rule_plain}).

**The idea**: no change. The page doesn't count the parts of the score.

**Methodology, the score section**

A4-K-Meth-head:

> Four scores so far

A4-K-Meth-score-G:

> The AI Availability Score (AIAS™) reports each part as its own score, from 0 to 100. A part is added only after its method is tested and published, and so far that’s true of four: Presence, Consistency, Coverage and Grounding.

A4-K-Meth-score-S:

> The AI Availability Score (AIAS™) reports each part as its own score, from 0 to 100. A part is added only after its method is tested and published, and so far that’s true of four: Presence, Consistency, Coverage and Sentiment.

**Methodology, "Where the score stands today"** (replaces the Grounding sentences ending "Grounding is not part of the score.")

A4-K-Meth-stand-G-A:

> AIAS 4.0 ({month}) added Grounding as the fourth score: after a marginal first test, a second round of answers three weeks later completed its gate by a rule fixed in advance, and on the newest models it stayed separate from the other three scores ({n_u4} brands).

A4-K-Meth-stand-G-B:

> AIAS 4.0 ({month}) added Grounding as the fourth score: after a marginal first test, a second round of answers three weeks later completed its gate by a rule fixed in advance, and on the newest models it overlapped partly with {g_partners} ({g_stat}, {n_u4} brands).

A4-K-Meth-stand-G-U:

> AIAS 4.0 ({month}) added Grounding as the fourth score: after a marginal first test, a second round of answers three weeks later completed its gate by a rule fixed in advance; whether it adds to the other three taken together couldn’t be determined ({cause_plain}).

A4-K-Meth-stand-S (replaces the Sentiment sentences ending "it stays provisional until human ratings check the AI judge."; classes S-A, S-B, S-U):

> AIAS 4.0 ({month}) added Sentiment as the fourth score: a redesigned measure, fixed in advance, passed its test on answers it had never seen, {s_structure_clause}; it stays provisional until people’s ratings check the AI judges.

A4-K-Meth-N (no part for 4.0; one sentence after the Grounding and Sentiment sentences, once v1.22 Paper B and v1.21 are published):

> Neither Grounding nor the redesigned Sentiment has passed its gate yet, so the next release waits for whichever part passes first.

**Methodology, "What comes next"**

A4-K-Meth-next-G:

> That leaves five parts: Presence, with Ranking reported inside it; Consistency; Coverage, published in AIAS 3.0; Grounding, published in AIAS 4.0; and Sentiment. The one still planned becomes AIAS 5.0, the last validated release, when it passes its own test set in advance.

A4-K-Meth-next-S:

> That leaves five parts: Presence, with Ranking reported inside it; Consistency; Coverage, published in AIAS 3.0; Sentiment, published in AIAS 4.0; and Grounding. The one still planned becomes AIAS 5.0, the last validated release, when it passes its own test set in advance.

**Methodology, glossary**

A4-K-Gloss-AIAS-G:

> So far there are four, Presence, Consistency, Coverage and Grounding, reported side by side.

A4-K-Gloss-G (new entry):

> When AI searches the web to answer, how often does the answer rest on the brand’s own website? The fourth published score (AIAS™ 4.0), read from search-on answers.

A4-K-Gloss-AIAS-S:

> So far there are four, Presence, Consistency, Coverage and Sentiment, reported side by side.

A4-K-Gloss-S (new entry):

> How favourably do AI answers describe the brand next to the brands named beside it? The fourth published score (AIAS™ 4.0), judged by AI models and provisional until people check those judges.

**Methodology, versions list**

> {month} · AIAS 4.0: {report_title}. Five categories, the newest models, {part} added

**Tools** (Explore card)

A4-K-Tools-head:

> Four scores so far

A4-K-Tools-text:

> Presence, Consistency, Coverage and {part} are published and reported side by side. Ranking is reported as part of Presence (v1.16). One more part is planned, and it becomes AIAS 5.0 when it passes its test.

**Sample diagnostic**: no change by default (as AIAS 3.0, open call 4 there).

**About**: no change.

**Featured study** (if Pablo features AIAS 4.0)

A4-K-Feat-G:

> AIAS 4.0 adds a fourth score, Grounding: when AI searches the web to answer, how often the answer rests on a brand’s own website.

A4-K-Feat-S:

> AIAS 4.0 adds a fourth score, Sentiment: how favourably AI answers describe a brand next to the brands named beside it, provisional until people check the AI judges.

## 11. Open calls for Pablo (each with a default)

1. **Class B from G3 UNDETERMINED.** The locked table puts an undetermined Coverage pair in class B, whose locked REPORT_HEADLINE says "with some overlap with the other three". Default: print the locked REPORT_HEADLINE in the report as locked, and use A4-Bu on the site, which says the pair couldn't be settled.
2. **The Sentiment path's wording** rests on unlocked working notes. Default: use section 8 only after the separate Sentiment release pre-registration is locked, and re-check every line against it.
3. **Home tiles' floors** (`{g_floor}`, `{s_floor}`) are read from the paper's rating rule on the day. Default: as the paper states them.
4. **The precision line (A4-V-G2-precision)** puts the pre-registration's "about one case in four" in plain words. Default: print it in every class beside the joint test, as choice 10's default says.
5. **Featured study.** Default: AIAS 4.0 replaces the featured card in A and B; in U the card stays as it is.
6. **"found" and "short" come from the published abstract** (CLAUDE.md step 7). Default: these lines are candidates, checked against the abstract on the day.
