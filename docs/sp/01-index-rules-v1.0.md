# AI Presence Index rules, version 1.0

*Finished draft for Pablo's review · Sun 29 Nov 2026 · branch `sp-drafts-v1` · nothing published*

Built from `claude/index-rules-v1-draft.md` (Mon 23 Nov), which follows the S&P lessons work order v1.2, section 1 and section 5 steps 2 to 7. Pablo approved items (a) to (q) on Mon 23 Nov, 7:58 am ("Ok to all"). For these rules that settles (b) the panel review at AIAS 5.0 and the 10-brand threshold, (i) the standing rules, among them rule 4 on restatement and rule 5 on equal release, and (l) no advance notice to brands.

**Gate.** Full gate and Claims Register rows before publication. Publish after the AIAS 6.0 Preview (about Dec 18 to 23), or after Dec 14 only if the control chat finds a quiet slot. Nothing goes live before Dec 14.

**Marks.** `[OPEN n]` is a question still with Pablo, listed with its default at the end and in the review packet. `[CONFIRM]` is a fact to check against its primary record before publication. `[TO COMPUTE]` is a number that comes from code on the data, never typed in. `[WHEN LIVE]` is a line that stays off the public page until the thing it describes exists.

---

## Part A. The rules (internal master)

### A1. What the Index is

The AI Presence Index is the public table of brands by Presence, one table per category. Brands are ordered by Presence, with Consistency beside it. Tied brands share a place ("=3"), a column shows places moved since the round before, and a switch picks the round. A place compares brands inside one category, on one panel, on one date. It says nothing about sales, quality or reputation, and categories are never compared with each other.

The Index went live on the site on Wed 11 Nov 2026 (website commit 75867c4, 8:52 pm CT, checked in the site's git log on Sun 29 Nov). It replaced "AIAS™ standings". No ™ until a filing decision is made.

Today it holds five categories, 112 brands and three rounds, all from the AIAS 2.0 deposit `[CONFIRM the counts at publication]`.

### A2. Dates

Every round shows the date its answers were collected.

| Round | Collected | Before or after launch | Label on the page |
|---|---|---|---|
| 1 | Omnibus wave 1, May 20 to 26, 2026 `[CONFIRM per category]` | Before | "From [study ID], AIAS 2.0 deposit" `[CONFIRM study IDs per category]` |
| 2 | 10 June 2026 | Before | same |
| 3 | 9 November 2026 | Before | same |
| 4 onward | Set by the yearly calendar (A10) `[OPEN 9]` | After | Round number and date |

All three current rounds come before the launch, so each carries the label of the study it comes from.

### A3. The panel

- The Index keeps the fixed 2024 to 2025 panel of six models for now, because a fixed panel keeps rounds comparable.
- The six models are Claude Opus 4.5, Claude Sonnet 4.5, GPT-4o, GPT-4o mini, Gemini 2.5 Flash and Gemini 2.5 Flash Lite, at temperature 0 and 2,048 tokens, one call per probe and model (`claude/v0_40-mega-prompt.md`, "Legacy arm"). `[CONFIRM the exact model IDs from the AIAS 2.0 deposit's own files]`
- Gemini 2.5 Flash's answers can stop at the token cap, so its counts are a floor. The rules page says so in one line, as the site already does.
- The panel is reviewed at AIAS 5.0, target late March 2027 (approved (b)).
- A move to current models happens only through a pre-registered overlap: one round measured on both panels, the rule for joining the two series fixed before scoring, and the old series kept and labeled. The overlap study needs Pablo's go when it is drafted.
- When a panel model is retired, every brand in the Index goes on Watch until it is measured again, and a round measured without that model carries "(prelim)" `[OPEN 1]`.
- Per category, the rank correlation between the fixed panel and the wider model sets already run (v0.32, v0.33 and the current-model studies) goes on the rules page `[TO COMPUTE; first look in the Tue 12/1 sweep, labeled exploratory]`.

### A4. Who's in

- A category is listed when at least 10 brands are scored in it (approved (b)). The five listed categories hold 16, 24, 24, 24 and 24 brand units (headphones, skincare, cosmetics, cars, spirits; 112 in all), so none falls below 10 `[CONFIRM at publication]`.
- A brand in its first round shows "new" in the places-moved column.
- A brand that closes stays listed while models still name it, marked "closed", because phantom presence is a finding. It leaves the table in the first round in which no panel model names or recognizes it, and the page says why.
- A renamed brand keeps its brand ID (brand master rule B2). Its row shows the new name with "formerly [old name]" `[OPEN 2]`.
- Every removal of a brand or a category carries its reason on the page.

### A5. Buffers

- A brand keeps its band, or its place in a category's top list, until it crosses the edge by more than the noise width measured from the data. Bands come in January (work order section 5, step 1), and their names wait for item (f) `[WHEN LIVE]`.
- The noise width is computed from the rounds already in hand and printed on the rules page with its source `[TO COMPUTE]`. For context only, and never as the value of this rule: on the published data one answer moves Presence by 1.85 or 1.86 points and one model's recognition by 5.6, and between rounds nine in ten brands moved 3.7 to 5.6 points or less (`claude/paper-to-tool-gap-nov18.md`).
- A listed category stays listed until it falls below 10 brands for two rounds in a row.

### A6. Labels on a score

- **Concentration flag.** A score carries the flag when one model supplies more than half of the brand's mentions `[OPEN 7]`.
- **"(prelim)".** Any score from an incomplete panel, or shown before its review gate, carries "(prelim)" wherever it appears (standing rule 1, approved (i)). Its public name waits for item (f) `[OPEN 8]`.
- **Watch.** In the Index a brand goes on Watch only when a panel model is retired, and stays there until it is measured again. That's a rule with no judgment in it. When the new measurement leaves the score unchanged, a short "no change" note closes the Watch and says why. Its public name waits for item (f) `[OPEN 8]`.
- **"Not scored".** No score is shown when the answers fall below a stated floor, and the page says why `[OPEN 6]`. The existing rule stays: Consistency is "Not rated" when a brand is named fewer than six times.
- **Outlook** (positive, stable or negative) stays out of version 1.0. It comes only after the transition tables give base rates (section 5, step 4), and its definition needs Pablo's go.
- **Movement per round.** Each round reports, per category, the average band movement, the ratio of risers to fallers and the share of brands trending down `[WHEN LIVE]`.
- **Peer view.** Each brand is shown against its category's median and quartiles, beside its place (work order 11c) `[WHEN LIVE]`.

### A7. Category figures

If the Index ever shows a category-level number across rounds, it uses only the brands present in both rounds, or it adjusts for brands joining and leaving, and the page says which.

### A8. Restatement

- A published round is restated only for an input error, a collection fault or a rule applied wrongly (standing rule 4, approved (i)).
- The problem must be found within 14 days of the round's publication `[OPEN 3]`.
- A correction uses only the data that existed when the round was measured. Anything learned later goes into the next round.
- The earlier value stays visible beside the corrected one.
- Each restatement gets its corrections-log row the day it is published (standing rule 2), saying what changed and whether any number changed.
- A score never changes because of argument or payment. A named brand can report a factual error or new information, such as a rename or a closure, through the contact line.

### A9. Changing the rules

- The rules carry a version and a date under `claude/versioning-convention.md`: 1.0 at publication, 1.1 and 1.2 for corrections, 2.0 for a rewrite.
- Every change goes into the change table (A11): previous rule, new rule, date it takes effect, reason.
- Before any change that affects scores, the change is posted on the Methodology page for comment `[OPEN 4]`, and one round is computed under both the old and the new rule, with both shown.
- Values already published are never recomputed under a new rule. If a back series under the new rule is ever shown, it's labeled as computed under rules written later (principle 2).

### A10. Calendar and equal release

- The dates of the year's Index rounds are published each January `[OPEN 9]`.
- Index changes go public at the same moment for everyone, so no client sees them first (standing rule 5, approved (i)).
- Brands get no advance notice of public Index rounds (approved (l)). A paid Diagnostic is a separate thing and goes to its own client first.

### A11. Change table

| Version | Takes effect | Previous rule | New rule | Reason |
|---|---|---|---|---|
| 1.0 | [date of publication] | None. From Nov 11, 2026 the Index ran under the site's fixed box only | First written rules (this page) | Rules before they are needed (principle 5) |

---

## Part B. Methodology page text (public)

*Lines marked `[OPEN]`, `[TO COMPUTE]` or `[WHEN LIVE]` in Part A stay out of this text until they are settled.*

### AI Presence Index rules

*Version 1.0 · [date of publication]*

The AI Presence Index shows where brands stand in AI answers, category by category. I wrote these rules down so anyone can see how the tables are built: when the Index started, which models it asks, which brands and categories it lists, how a score is labeled, when a published round can be corrected, and how the rules themselves change.

#### What a place means

Each category has its own table, with brands ordered by Presence and Consistency beside it, and tied brands sharing a place. A place compares brands inside one category, on one panel of AI models, on one date. It doesn't measure sales, quality or reputation, so please never compare places across categories.

#### Dates

The Index went live on 11 November 2026, and each round shows the date its answers were collected. The first three rounds were collected on [round 1 dates], 10 June 2026 and 9 November 2026, before the launch, for published studies, and each one carries the name of the study it comes from.

#### The panel

Every round asks the same fixed panel of six AI models released in 2024 and 2025: [the six models, with their IDs]. Keeping the panel fixed is what keeps rounds comparable. One of them, Gemini 2.5 Flash, sometimes runs out of room before it finishes an answer, so its counts are a floor.

I'll review the panel at AIAS 5.0 [target date, as public wording allows]. A move to newer models will happen only through a pre-registered overlap, with one round measured on both panels and the rule for joining the two series fixed before scoring. The old series stays on the site, labeled.

If a panel model is retired, every brand in the Index goes on Watch until it's measured again, and a round measured without one of the six models is marked "(prelim)".

[How closely this panel's order matches wider sets of models, per category: figure and source.]

#### Which categories and brands are listed

- A category is listed when at least 10 brands are scored in it, and it stays listed until it falls below 10 for two rounds in a row.
- A brand in its first round shows "new" in place of a change.
- A brand that has closed stays listed while AI models still name it, marked "closed". Models that keep naming a closed brand are a finding in themselves.
- A brand that is renamed keeps its record under its new name.
- Every removal says why.

#### Labels on a score

- **Concentration flag:** most of the brand's mentions come from one model.
- **(prelim):** the score comes from an incomplete panel, or is shown before its review is complete.
- **Watch:** a model in the panel has been retired and the brand hasn't been measured again yet. When the new measurement leaves the score unchanged, a short note says so and the Watch ends.
- **Not scored:** too few answers for a score, and the page says why.
- **Not rated:** Consistency is rated only for brands named at least six times.

#### Corrections to a published round

I correct a published round only for an input error, a collection fault or a rule applied wrongly, and only when the problem is found within [window] of publication. The correction uses only the data that existed when the round was measured, and anything learned later goes into the next round. The earlier value stays visible beside the corrected one, and the corrections log records what changed and whether any number changed. A score never changes because of argument or payment.

To report an error or new information, such as a closure or a new name: [site's existing contact line].

#### How these rules change

These rules carry a version number and a date, and every change is listed below with the previous rule, the new rule, the date it takes effect and the reason. Before any change that affects scores, I post it here for comment for [period] and compute one round under both the old and the new rule.

[Change table, as Part A, A11.]

#### Calendar and release

The dates of the year's Index rounds are published here each January. Every round and every change to the Index goes public at the same moment for everyone, so no client sees it first, and brands get no advance notice.

Independence: [link to the independence statement].

---

## Part C. The box under every Index table

It builds on the fixed box live since Nov 11.

> **About this table.** Places compare brands in this category only, measured on one fixed panel of six AI models (2024 to 2025) with this category's questions, on the date shown. A place says nothing about sales, quality or reputation, so never compare across categories. Tied brands share a place. "(prelim)" means an incomplete panel or a review still under way. Watch means a panel model was retired and the brand hasn't been measured again yet. "Closed" means the brand has closed and models still name it. Rounds before 11 November 2026 come from published studies. Rules, corrections and the round calendar: [link to AI Presence Index rules, version 1.0].

- The box shows only the labels that appear in that table, and the link carries the rest.
- The concentration flag's symbol and "not scored" join the box once they are in the data `[WHEN LIVE]`.
- The box carries the rules' version number, so a reader can tell which rules built the table.

---

## Part D. Agreement with the other S&P pages

- **Restatement window.** The independence statement (control 7) and the corrections log (rule 2, Pablo's "Ok to all" of Tue 11/24 on its question 8) both use 14 days for Index rounds. All three pages carry the same figure.
- **Equal release, no advance notice, right of reply.** Same wording here (A8, A10) and in the independence statement (controls 8 and 9).
- **January.** The yearly attestation is signed in January, beside this calendar, so one January post can carry both.

## Part E. Before publication

1. Confirm the six model IDs from the AIAS 2.0 deposit, and the round 1 dates and study IDs per category.
2. Compute the noise width and the panel-match figure in code.
3. Re-count brands per listed category (A4).
4. Pablo's answers to the open questions below, and item (f) for public names.
5. Full gate in a fresh session, and Claims Register rows for every number and date in Parts B and C.

## Open questions (defaults in the review packet)

1. Panel models near retirement. Claude Opus 4.5's earliest retirement was 2026-11-24 and Claude Sonnet 4.5's is 2026-11-30 (tentative), per `claude/v0_40-mega-prompt.md`.
2. How long a renamed brand shows "formerly [old name]". The draft left the number of rounds open.
3. The 14-day restatement window (proposed in the work order, used by the corrections log).
4. The comment period before a rule change. No length is in the project docs.
5. Closed by the count in A4: no listed category is below 10 brands.
6. The "not scored" floor for Presence. The work order gives none.
7. The concentration flag at "more than half" (proposed).
8. Public names for "(prelim)" and Watch (item (f)).
9. The 2027 round calendar. No 2027 dates exist in the project docs.

## Revision notes

- Draft 1 · 23 Nov 2026 · first draft from work order v1.2 (`claude/index-rules-v1-draft.md`).
- v1.0 candidate · 29 Nov 2026 · whole document · public text rewritten in Pablo's voice (first person, connected sentences, no contrasts); launch date confirmed from the site log; the brand count per category checked; open question 5 closed; no decision, number or date changed.
