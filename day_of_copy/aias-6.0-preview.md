# Day-of copy: AIAS 6.0 Preview

Written Mon 2026-11-30 (runner, BOOST 2 item e) ahead of the Preview's data lock. Nothing here is a result. Every value is a placeholder in braces, filled on the day from the scorer's outputs (`osf/aias_6_0_preview/outputs/results_aias_6_0_preview.json`) and the paper fill (`HEADLINE`, `REPORT_HEADLINE`, `W1_SENTENCE`). Copy lines are the lines that start with `>`; each one passed `voice_check.py` with 0 HARD (see `voice_check_output.txt`).

## Contents

1. Sources and outcome classes
2. Selection key (outcome to blocks)
3. Placeholders
4. Class A_k: the three parts measured are separate
5. Class B: partly separate (three variants)
6. Class C: drafting pauses
7. Class U: not determined (two causes)
8. Sentences that travel with every class (W1, Ranking, Grounding, Sentiment)
9. Keeps-up copy, page by page
10. Open calls for Pablo

## 1. Sources and outcome classes

- **Classes and their conditions:** pre-registration §6.5 (H_Structure: CONFIRMED, PARTIAL, FALSIFIED, UNDETERMINED) and §6.6 (wording classes A, A_k, B, C, U, rules W1 to W5), `osf/aias_6_0_preview/prereg/PRE_REGISTRATION_aias_6_0_preview.md` at tag `aias-6-0-preview-prereg-r1` (branch `aias-6.0-preview`).
- **Component status words** (DISTINCT, PARTLY DISTINCT, NOT DISTINCT, UNDETERMINED): §6.4. **Gate rows** (PASS, PASS retest pending, MARGINAL, FAIL, UNDETERMINED, NOT RUN): §4.2.
- **Report wording:** `papers/aias_6_0_preview/fill_paper_aias6.py` (`REPORT_HEADLINE`, `W1_SENTENCE`), branch `preview-6.0-draft`; DEVIATIONS Entries 1 to 3 and 5 (`osf/aias_6_0_preview/anchor/DEVIATIONS.md`, branch `aias-6.0-preview`): Sentiment's legacy reading not printed, the report's own words for the headline, Ranking described inside Presence, release names AIAS 3.0 to 5.0.
- **What is reachable:** `rehearsal/RUNBOOK_preview_6.0.md` §0 (branch `rehearsal-preview-6.0`): Ranking can't reach PASS (a Stage 1 leg is MARGINAL), Grounding's gate is MARGINAL and can only go down, Sentiment is NOT RUN, Coverage's gate is PASS. So the included set is Presence, Consistency and Coverage (k = 3). With k = 3, §6.5 gives:
  - **A_k** (CONFIRMED): Consistency and Coverage both DISTINCT.
  - **B** (PARTIAL): at least one PARTLY DISTINCT, none NOT DISTINCT, none UNDETERMINED.
  - **C** (FALSIFIED): Consistency or Coverage NOT DISTINCT (then d = 2 and u = 0).
  - **U** (UNDETERMINED): an N3 model dropped (§4.3), or Consistency or Coverage UNDETERMINED (k − u < 3).
  - **A** (all six parts, k = 6) can't happen at this data lock. No copy is written for it; if it ever arose, the locked §6.6 sentence is the only wording.

## 2. Selection key

| Outcome at the data lock | H_PC_N3 (W1) | Blocks to use |
|---|---|---|
| A_k: Consistency DISTINCT, Coverage DISTINCT | CONFIRMED | PV-Ak-sum, PV-Ak-lead, PV-W1-conf, PV-R, PV-G, PV-S, keeps-up PV-K-*-Ak |
| B: Consistency PARTLY DISTINCT, Coverage DISTINCT | MARGINAL | PV-B1-sum, PV-B1-lead, PV-W1-marg, PV-R, PV-G, PV-S, keeps-up PV-K-*-B |
| B: Consistency DISTINCT, Coverage PARTLY DISTINCT | CONFIRMED | PV-B2-sum, PV-B2-lead, PV-W1-conf, PV-R, PV-G, PV-S, keeps-up PV-K-*-B |
| B: both PARTLY DISTINCT | MARGINAL | PV-B3-sum, PV-B3-lead, PV-W1-marg, PV-R, PV-G, PV-S, keeps-up PV-K-*-B |
| C: Consistency or Coverage NOT DISTINCT | any | none public: PV-C (internal note only) |
| U: an N3 model dropped (§4.3) | none run | PV-U1-sum, PV-U1-lead, PV-R, PV-G, PV-S, keeps-up PV-K-*-U |
| U: Consistency or Coverage UNDETERMINED | any | PV-U2-sum, PV-U2-lead, the W1 line for its word, PV-R, PV-G, PV-S, keeps-up PV-K-*-U |

Ranking line: PV-R takes the v1.14 gate word (final after Stage 2, else Stage 1 with "retest pending"; W3). Grounding line: PV-G takes v1.13's gate as last issued (MARGINAL today; FAIL only if a Stage C2 re-issue downgrades it).

## 3. Placeholders

`{n}` units in the structure tests; `{rho_pc}` H_PC_N3 ρ_w; `{cov_partners}` the earlier parts Coverage is only partly separable from (from the B headline's own list, for example "Presence" or "the earlier parts taken together"); `{stat_cov}` the statistic behind that (ρ or R_adj, as the paper prints it); `{n_full}` units with a full profile; `{title}` the paper or report title (Pablo's call, open item 3 in the runbook); `{month}` month of publication; `{r_gate}` Ranking's gate word as the Preview reads it, in lower case words ("marginal", "a fail", "not determined"); `{partial_part}` the part that is PARTLY DISTINCT ("Consistency", "Coverage", or "Consistency, and Coverage too,"); `{stat_partial}` its statistic as the paper prints it; `{undetermined_part}` the part whose status is UNDETERMINED; `{cause_plain}` the U cause in plain words, taken from `REPORT_HEADLINE`.

## 4. Class A_k: the three parts measured are separate

**PV-Ak-sum** (one line; Studies "found", 61 to 160 characters)

> On the newest AI models, Presence, Consistency and Coverage turned out to be three separate readings of a brand, in a first provisional look at every part.

**PV-Ak-lead** (study page "In short", 4 sentences)

> We read every part of AI Availability measured so far on the newest model of each of three providers, for the same 112 brands in five categories, and tested with rules fixed in advance whether each part is a reading of its own. Presence, Consistency and Coverage each were, so the profile shows those three scores side by side for the {n_full} brands rated on all of them. Ranking is reported inside Presence, Grounding sits below the profile while it’s under review, and Sentiment has no score on these models yet. It’s a provisional reading: we publish no combined number, and Coverage stays provisional until its own release.

## 5. Class B: partly separate

**PV-B1-sum** (Consistency partly separable from Presence)

> On the newest AI models, Presence, Consistency and Coverage read a brand separately, though Consistency moves partly with Presence ({rho_pc}).

**PV-B1-lead**

> We read every part of AI Availability measured so far on the newest model of each of three providers, for the same 112 brands in five categories, and tested with rules fixed in advance whether each part is a reading of its own. Coverage was, and Consistency was only partly separate from Presence ({rho_pc}, {n} brands), so all three stay in the profile, with that overlap stated beside Consistency. On the retiring six-model panel the two had stayed apart for five months, which makes this the first question for the next round of tests. It’s a provisional reading, and we publish no combined number.

**PV-B2-sum** (Coverage partly separable)

> On the newest AI models, Presence and Consistency read a brand separately, and Coverage is only partly separate from {cov_partners} ({stat_cov}).

**PV-B2-lead**

> We read every part of AI Availability measured so far on the newest model of each of three providers, for the same 112 brands in five categories, and tested with rules fixed in advance whether each part is a reading of its own. Presence and Consistency stayed separate, and Coverage was only partly separate from {cov_partners} ({stat_cov}, {n} brands), though its own first test had found it separate pair by pair. All three stay in the profile with that overlap stated, and it becomes the first question for Coverage’s release. It’s a provisional reading, and we publish no combined number.

**PV-B3-sum** (both partly separable)

> On the newest AI models, Consistency and Coverage each overlap partly with the parts before them, so the three readings of a brand are only partly separate.

**PV-B3-lead**

> We read every part of AI Availability measured so far on the newest model of each of three providers, for the same 112 brands in five categories, and tested with rules fixed in advance whether each part is a reading of its own. Consistency was only partly separate from Presence ({rho_pc}), and Coverage only partly separate from {cov_partners} ({stat_cov}), in both cases between our two bars. All three stay in the profile with the overlaps stated, and those overlaps are the first questions for the next round of tests. It’s a provisional reading, and we publish no combined number.

## 6. Class C: drafting pauses

**PV-C** (internal; not for the site)

> No public copy: under the pre-registration, drafting pauses at this result and Pablo decides the direction from a one-page options memo.

Nothing goes on the site, and no keeps-up page changes, until Pablo's decision. The memo's options (qualified Preview, hold for t5, the overlapping part back to redesign) come from §6.6.

## 7. Class U: not determined

**PV-U1-sum** (an N3 model dropped under the §4.3 rule)

> On the newest AI models, how the parts of AI Availability relate couldn’t be tested: one of the three models was dropped under a rule set in advance.

**PV-U1-lead**

> We set out to read every part of AI Availability measured so far on the newest model of each of three providers, for the same 112 brands in five categories. One of the three models answered too few of its questions, so under a rule fixed in advance the structure test wasn’t run. The page shows the scores each part’s own study published, with their labels, and makes no claim about how the parts relate. It’s a provisional reading, and we publish no combined number.

**PV-U2-sum** (a part's status could not be determined)

> On the newest AI models, how the parts of AI Availability relate couldn’t be determined: too few brands were rated to settle {undetermined_part}.

**PV-U2-lead**

> We read every part of AI Availability measured so far on the newest model of each of three providers, for the same 112 brands in five categories, and tested with rules fixed in advance whether each part is a reading of its own. For {undetermined_part} too few brands were rated to reach a verdict ({n} brands, below the floor we set), so we can’t say yet how the parts relate. The profile is shown with its labels, and no claim about structure is made. It’s a provisional reading, and we publish no combined number.

## 8. Sentences that travel with every class

W1, one of these in every class where the test ran (wording from `W1_SENTENCE`, put in plain words):

**PV-W1-conf**

> Presence and Consistency stay separate on the newest models too, which AIAS 2.0 had shown only on the retiring panel.

**PV-W1-marg**

> Presence and Consistency stay separate on the newest models, with some coupling between them ({rho_pc}).

**PV-W1-fals** (comes with class C only; for the options memo)

> On the newest models Consistency moves with Presence ({rho_pc}), so AIAS 2.0’s finding that they’re separate holds on the retiring panel only.

**PV-W1-und**

> Whether Presence and Consistency stay separate on the newest models couldn’t be determined, because too few brands were rated on both.

Ranking (W3; DEVIATIONS Entry 3). Use the first while v1.14's Stage 2 file is missing, else the second.

**PV-R-pending**

> Ranking is reported as part of Presence, and its retest on a second round of answers is still pending.

**PV-R-final**

> Ranking is reported as part of Presence; its retest on a second round of answers came out {r_gate}, so that stays as it is.

Grounding (§4.1, §4.2). MARGINAL today; the second line only if a Stage C2 re-issue downgrades it to FAIL.

**PV-G-marg**

> Grounding is shown below the profile while it’s under review: its first test came out marginal, so its links to the other parts are printed as a description only.

**PV-G-fail**

> Grounding isn’t shown in the profile, because its first test, issued again before this reading, didn’t pass.

Sentiment (DEVIATIONS Entry 1; runbook item 6).

**PV-S**

> Sentiment has no score on these models yet, so it isn’t part of this reading.

## 9. Keeps-up copy, page by page

The Preview releases no part, so the 🔄 pages change only where they describe what has been read on the newest models. The status chips and the "Two scores so far" copy stay as they are in every class (messaging standard: the Preview is never called a release). Each line gets a Claims Register row naming the Preview's paper.

**Home** (AIAS section, after "Two parts are published ..."; one line, by class)

PV-K-Home-Ak:

> A first provisional look at every part on the newest models, the AIAS 6.0 Preview, found Presence, Consistency and Coverage to be three separate readings of a brand.

PV-K-Home-B:

> A first provisional look at every part on the newest models, the AIAS 6.0 Preview, found {partial_part} only partly separate from the parts before it, and we report that overlap beside its score.

PV-K-Home-U: no line on Home; the AIAS section stays as it is.

**The idea**: no change in any class. The page describes the idea and the evidence for it; it doesn't list the parts of the score.

**Methodology, "Where the score stands today"** (one sentence appended after the Grounding sentences, by class)

PV-K-Meth-Ak:

> In the AIAS 6.0 Preview ({month}), a provisional reading of every part on the newest models, Presence, Consistency and Coverage were three separate readings of a brand ({n} brands), and Presence and Consistency stayed apart on those models too.

PV-K-Meth-B:

> In the AIAS 6.0 Preview ({month}), a provisional reading of every part on the newest models, {partial_part} was only partly separate from the parts before it ({stat_partial}, {n} brands), so that overlap is the first question for its next test.

PV-K-Meth-U:

> The AIAS 6.0 Preview ({month}), a provisional reading of every part on the newest models, couldn’t determine how the parts relate: {cause_plain}.

**Methodology, versions list** (every class except C)

> {month} · AIAS 6.0 Preview: {title}. All parts on one panel, provisional

**Methodology, "What comes next"**: no change in any class; the Preview doesn't move a part from planned to published.

**Tools** (Explore card "Two scores so far", Standings, brand lookup): no change in any class. They show AIAS 2.0's published scores, and the Preview publishes no new score.

**About**: no change in any class.

**Featured study** (only if Pablo features the Preview; today v0.40 is featured)

PV-K-Feat-Ak:

> Every part of AI Availability measured so far, read on the newest AI models in one week: Presence, Consistency and Coverage came out as three separate readings of a brand.

PV-K-Feat-B:

> Every part of AI Availability measured so far, read on the newest AI models in one week: the parts mostly read a brand separately, and the overlap we found is named beside the part it touches.

PV-K-Feat-U: no featured card; v0.40 stays featured.

## 10. Open calls for Pablo (each with a default)

1. **Featured study.** Default: the Preview becomes the featured study in A_k and B; v0.40 stays featured in U.
2. **"found" and "short" must come from the abstract** (CLAUDE.md step 7). Default: these lines are the candidates, checked against the published abstract on the day and cut back where the abstract says less.
3. **Home line in class U.** Default: no Home line; Methodology carries the one sentence.
