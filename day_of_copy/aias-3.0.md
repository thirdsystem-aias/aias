# Day-of copy: AIAS 3.0 (the Coverage release)

Written Mon 2026-11-30 (runner, BOOST 2 item e) ahead of AIAS 3.0's data lock. Nothing here is a result: every value is a placeholder in braces, filled on the day from `osf/aias_3_0/outputs/aias_3_0_values.json` (written by `papers/aias_3_0/datalock_aias3.py`, branch `aias-3.0-draft`). Copy lines start with `>`; each one passed `voice_check.py` with 0 HARD (see `voice_check_output.txt`).

**Which part.** AIAS 3.0 is the Coverage release (pre-registration title, and Pablo's release-name rule of Thu Nov 12, 6:57 am: "AIAS 3.0 = the next part that passes its gate (Coverage first in line)"; Ranking "is reported as part of Presence"). The brief for this lane called it "AIAS 3.0 (Ranking)"; no AIAS 3.0 for Ranking exists, so this file is written for Coverage (open call 1).

## Contents

1. Sources and outcome classes
2. Selection key (outcome to blocks)
3. Placeholders
4. Class A: Coverage is a separate third reading
5. Class B: Coverage adds, with some overlap (two variants)
6. Class C: drafting pauses
7. Class U: the joint test couldn't be settled
8. Sentences that travel with every class (W1 composite, W3, W4, W5, W6)
9. Keeps-up copy, page by page
10. Open calls for Pablo

## 1. Sources and outcome classes

- **Classes A, B, C, U, their conditions and the locked HEADLINE and REPORT_HEADLINE:** pre-registration §6.2, `osf/aias_3_0/prereg/PRE_REGISTRATION_aias_3_0.md` at tag `aias-3-0-prereg-r1` (`2545427`, locked Fri 2026-11-27).
- **Governing verdicts:** G1 Coverage Paper A gate (v1.12, PASS, fixed); G2 H3_Cov_Joint (§5.2: CONFIRMED, MARGINAL, FALSIFIED, UNDETERMINED); G3 the Preview's Coverage status (§5.4: DISTINCT, PARTLY DISTINCT, NOT DISTINCT, UNDETERMINED, or not issued); G4 the calibration (§4.5: NO COMPOSITE or CANDIDATE COMPOSITE), which sets W1 and never the class.
- **Fixed sentences W1 to W9:** §6.3. **Class B's number:** DEVIATIONS Entry 5 (the release's own R_adj), `osf/aias_3_0/anchor/DEVIATIONS.md`, branch `aias-3.0-scorer`.
- **What is still open on the day:** `rehearsal/RUNBOOK_aias_3.0.md` (branch `rehearsal-aias-3.0`): the only input still missing is the Preview's results file (G3). The release runs of Sat 11/28 are done; the locked AIAS 4.0 pre-registration (§0.2, tag `aias-4-0-prereg-r1`) records them as G2 CONFIRMED, CANDIDATE COMPOSITE (not adopted) and class A with G3 not issued. So on the day G3 alone moves the class: DISTINCT or not issued gives A, PARTLY DISTINCT gives B, NOT DISTINCT gives C. U needs G2 UNDETERMINED and can't happen at this data lock; its copy is kept for completeness.

## 2. Selection key

| G2 (H3_Cov_Joint) | G3 (Preview's Coverage status) | Class | Blocks |
|---|---|---|---|
| CONFIRMED | DISTINCT, or not issued | A | A3-sum, A3-lead, A3-W1 (by G4), A3-W3, A3-W4, A3-W5 (by S-Q), keeps-up A3-K-*-A |
| CONFIRMED | PARTLY DISTINCT | B | A3-B2-sum, A3-B2-lead, A3-W1, A3-W3, A3-W4, A3-W5, keeps-up A3-K-*-B |
| MARGINAL | anything but NOT DISTINCT | B | A3-B1-sum, A3-B1-lead, A3-W1, A3-W3, A3-W4, A3-W5, keeps-up A3-K-*-B |
| FALSIFIED, or any G2 with G3 NOT DISTINCT | | C | none public: A3-C (internal note) |
| UNDETERMINED | anything but NOT DISTINCT | U | A3-U-sum, A3-U-lead, A3-W1, A3-W3, A3-W4, A3-W5, keeps-up A3-K-*-U (= A, with the U line in Methodology) |
| CONFIRMED | UNDETERMINED | not in the locked table | see open call 2 (default: A, with A3-G3-und beside it) |

W1 picks A3-W1-none (NO COMPOSITE) or A3-W1-cand (CANDIDATE COMPOSITE). W5 picks A3-W5-same or A3-W5-diff.

## 3. Placeholders

`{n_u3}` brands rated on all three scores (U3); `{r_adj}` H3_Cov_Joint's R_adj (the release's own, Entry 5); `{preview_partners}` and `{preview_stat}` the parts and statistic behind the Preview's PARTLY DISTINCT; `{cause_plain}` the U cause in plain words; `{candidate}` the selected candidate in plain words (from `CAL_COMPOSITE_SENTENCE`; the code name stays in the paper); `{rho_ap}` its |ρ_w(A, P)|; `{n_answers_sq}` Coverage answers changed by the apostrophe reading; `{sq_tests}` tests whose label changed; `{stat_b}` the overlap figure class B prints (R_adj, or the Preview's statistic when B comes from G3); `{composite_plain}` A3-W1-none or A3-W1-cand; `{month}` month of publication; `{pred_date}` the v0.43 amendment's deposit date.

## 4. Class A: Coverage is a separate third reading

**A3-sum**

> AIAS 3.0 adds Coverage, a third score, and on the newest AI models it reads a brand separately from Presence and Consistency, one at a time and together.

Locked alternative (REPORT_HEADLINE, class A, word for word): "Being named, being named evenly across AI models, and being named across buying situations are three different readings of a brand."

**A3-lead**

> AIAS 3.0 adds Coverage to the score: how many of its category’s buying situations AI answers name a brand in, given how often they name it at all. On the newest model of each of three providers, Coverage stayed separate from Presence and Consistency taken together ({n_u3} brands in five categories), as its first test had found for each of them on its own. {composite_plain} We measured Coverage in a single week of answers, so whether a brand’s Coverage holds over time hasn’t been tested yet.

## 5. Class B: Coverage adds, with some overlap

**A3-B1-sum** (G2 MARGINAL)

> AIAS 3.0 adds Coverage, a third score; on the newest AI models it overlaps a little with Presence and Consistency taken together ({r_adj}).

**A3-B1-lead**

> AIAS 3.0 adds Coverage to the score: how many of its category’s buying situations AI answers name a brand in, given how often they name it at all. On the newest model of each of three providers it was separate from Presence and from Consistency one at a time, and only partly separate from the two together ({r_adj}, {n_u3} brands), so we report it with that overlap stated. {composite_plain} We measured Coverage in a single week of answers, so whether a brand’s Coverage holds over time hasn’t been tested yet.

**A3-B2-sum** (G2 CONFIRMED, the Preview's status PARTLY DISTINCT)

> AIAS 3.0 adds Coverage, a third score; on the newest AI models it reads a brand mostly on its own, with some overlap found when every part was read at once.

**A3-B2-lead**

> AIAS 3.0 adds Coverage to the score: how many of its category’s buying situations AI answers name a brand in, given how often they name it at all. Our own test found it separate from Presence and Consistency taken together ({r_adj}, {n_u3} brands), while the AIAS 6.0 Preview, reading every part at once, found it only partly separate from {preview_partners} ({preview_stat}), so the release carries that overlap. {composite_plain} We measured Coverage in a single week of answers, so whether a brand’s Coverage holds over time hasn’t been tested yet.

## 6. Class C: drafting pauses

**A3-C** (internal; not for the site)

> No public copy: under the pre-registration, drafting pauses at this result and Pablo decides the direction from a one-page options memo.

The memo's options come from §6.2: release Coverage with the overlap stated, hold AIAS 3.0 for a second Coverage wave, or return Coverage to redesign. No keeps-up page changes until his decision.

## 7. Class U: the joint test couldn't be settled

**A3-U-sum**

> AIAS 3.0 adds Coverage, a third score, separate from Presence and Consistency one at a time; how far it overlaps the two together isn’t known yet.

**A3-U-lead**

> AIAS 3.0 adds Coverage to the score: how many of its category’s buying situations AI answers name a brand in, given how often they name it at all. Its first test found it separate from Presence and from Consistency, one at a time, and that’s what the release rests on, because whether it adds to the two together couldn’t be determined: {cause_plain}. {composite_plain} We measured Coverage in a single week of answers, so whether a brand’s Coverage holds over time hasn’t been tested yet.

## 8. Sentences that travel with every class

`{composite_plain}` in the leads is one of these two (W1, §6.3):

**A3-W1-none**

> No combination of the three scores passed our tests, so they’re reported side by side, as Presence and Consistency were in AIAS 2.0.

**A3-W1-cand**

> The three scores are reported side by side: one way of combining them, {candidate}, passed our tests on one week of answers, and we won’t adopt it until a round that measures Coverage again confirms it.

**A3-W2** (bridge to AIAS 2.0, in plain words; the locked W2 sentence stays word for word in the paper)

> AIAS 3.0 publishes its scores on the newest models, where Presence kept the brand order it had on AIAS 2.0’s panel and Consistency kept it only partly, so Consistency levels can’t be compared with AIAS 2.0’s published values.

**A3-W3** (Coverage over time; fixed, D2)

> Coverage has been measured in one week of answers, and the three-week repeat carried no Coverage questions, so whether a brand’s Coverage holds over time is still untested.

**A3-W4** (predictive validity; fixed, D3)

> Whether Coverage predicts later changes in US search interest is registered in our prospective study (v0.43, {pred_date}), and its result is due no earlier than 12 March 2027, after this release.

**A3-W5-same**

> Reading the typographic apostrophe in two brand names, a check we set in advance, changes no Coverage verdict and no verdict of this release.

**A3-W5-diff**

> Reading the typographic apostrophe in two brand names, a check we set in advance, changes {sq_tests}, so we report those as sensitive to coding ({n_answers_sq} Coverage answers affected).

**A3-W6** (reliability; carried in every sentence on Coverage's reliability)

> Across different samples of buying situations, Coverage’s reliability was marginal in its second paper (v1.19), so a brand’s score depends partly on which situations are asked.

**A3-W7** (status words)

> Coverage is now a published part of the score; we don’t call it validated yet, since its stability over time and its link to buyer behaviour haven’t been tested.

**A3-G3-und** (only if G3 is UNDETERMINED; open call 2)

> In the AIAS 6.0 Preview, Coverage’s place among the other parts couldn’t be determined, so this release rests on its own test.

## 9. Keeps-up copy, page by page

The release moves Coverage from planned to published, so every page that counts the published scores changes in A, B and U. Class C changes nothing. Each line gets a Claims Register row naming the AIAS 3.0 paper; the lines they replace are marked Cut.

**Home, AIAS section** (replaces "We measure it with the AI Availability Score (AIAS). Two parts are published ...")

A3-K-Home-A (classes A and U):

> We measure it with the AI Availability Score (AIAS). Three parts are published, each a score from 0 to 100 and reported on its own: Presence (does AI name the brand?), Consistency (how evenly do the AI models name it?) and Coverage (in how many buying situations does AI name it?).

A3-K-Home-B (class B; the same sentence, then):

> We measure it with the AI Availability Score (AIAS). Three parts are published, each a score from 0 to 100 and reported on its own: Presence (does AI name the brand?), Consistency (how evenly do the AI models name it?) and Coverage (in how many buying situations does AI name it?), which overlaps a little with the other two.

**Home, a Coverage tile beside the two score tiles** (all public classes; rule from v1.12 §2.4 as the Preview's §3 quotes it)

> 0 to 100, where 50 means a brand is named across its category’s buying situations as widely as its naming rate alone would predict. Rated for brands named at least 14 times, by at least two of the three models.

**The idea**: no change. The page doesn't count the parts of the score.

**Methodology, the score section** (replaces the heading "Two scores so far" and its two sentences)

A3-K-Meth-head:

> Three scores so far

A3-K-Meth-score:

> The AI Availability Score (AIAS™) reports each part as its own score, from 0 to 100. A part is added only after its method is tested and published, and so far that’s true of three: Presence, Consistency and Coverage.

A3-K-Meth-note: the line under it becomes A3-W1-none or A3-W1-cand.

**Methodology, "Where the score stands today"** (the first sentence, and the Coverage sentences ending "Coverage is not yet part of the score.")

A3-K-Meth-stand1:

> Three scores are published: Presence, how far AI recognizes and names the brand; Consistency, how evenly the AI models name it (AIAS™ 2.0); and Coverage, how many buying situations AI names it in, given how often it names it at all (AIAS™ 3.0).

A3-K-Meth-stand-A (replaces "Coverage is not yet part of the score."; class A):

> AIAS 3.0 ({month}) added Coverage as the third score: on the newest models it stayed separate from Presence and Consistency taken together ({n_u3} brands), and it was measured in one week of answers, so its stability over time is still untested.

A3-K-Meth-stand-B (class B):

> AIAS 3.0 ({month}) added Coverage as the third score, with some overlap with Presence and Consistency taken together ({stat_b}, {n_u3} brands); it was measured in one week of answers, so its stability over time is still untested.

A3-K-Meth-stand-U (class U):

> AIAS 3.0 ({month}) added Coverage as the third score on the strength of its first test; whether it adds to Presence and Consistency taken together couldn’t be determined ({cause_plain}), and its stability over time is still untested.

**Methodology, "What comes next"** (replaces from "That leaves five parts ..." to "Coverage is not yet part of the score.")

A3-K-Meth-next:

> That leaves five parts: Presence, with Ranking reported inside it; Consistency; Coverage, published in AIAS 3.0; Sentiment; and Grounding. Each of the two still planned becomes the next release when it passes its own test set in advance: AIAS 4.0, then 5.0, the last validated release.

**Methodology, glossary**

A3-K-Gloss-AIAS (replaces the AIAS entry's last sentence):

> So far there are three, Presence, Consistency and Coverage, reported side by side.

A3-K-Gloss-Cov (new entry, after Consistency):

> In how many of its category’s buying situations does AI name the brand, given how often it names it at all? The third published score (AIAS™ 3.0), reported beside Presence and Consistency.

**Methodology, versions list**

> {month} · AIAS 3.0: Named in Which Situations. Five categories, the newest models, Coverage added

**Tools** (Explore card "Two scores so far")

A3-K-Tools-head:

> Three scores so far

A3-K-Tools-text:

> Presence, Consistency and Coverage are published and reported side by side. Ranking is reported as part of Presence (v1.16). Two more parts are planned; each becomes the next release, AIAS 4.0 or 5.0, when it passes its test.

A3-K-Tools-stand (a note under Standings and the brand lookup, which keep AIAS 2.0's scores):

> Standings and the brand lookup show AIAS 2.0’s two scores on the six-model panel; Coverage was measured on the newest models only, so it isn’t shown here yet.

**Sample diagnostic**: no change by default (open call 4).

**About**: no change.

**Featured study** (if Pablo features AIAS 3.0)

A3-K-Feat-A:

> AIAS 3.0 adds a third score, Coverage: whether AI names a brand across the buying situations of its category or only in a few, read on the newest AI models.

A3-K-Feat-B:

> AIAS 3.0 adds a third score, Coverage: whether AI names a brand across the buying situations of its category or only in a few, with a small overlap with the other two scores.

## 10. Open calls for Pablo (each with a default)

1. **Which part AIAS 3.0 is.** The brief said Ranking; the locked pre-registration says Coverage. Default: Coverage, as locked.
2. **G2 CONFIRMED with G3 UNDETERMINED** is not a row of the locked §6.2 table (A needs G3 DISTINCT or not issued; B needs G3 PARTLY DISTINCT). Default: class A, resting on G2, with A3-G3-und printed beside it and a DEVIATIONS note that reads the table this way before the data lock.
3. **Home tile wording for Coverage** (the scale's 50 point). Default: as written, from v1.12 §2.4.
4. **Sample diagnostic.** Its line says a diagnostic reports "the two published scores". Default: leave it until Pablo decides whether a diagnostic computes Coverage; the diagnostic already reads buying situations as one of its readings.
5. **Featured study.** Default: AIAS 3.0 replaces the featured card in A and B; in U the featured card stays as it is.
6. **"found" and "short" come from the published abstract** (CLAUDE.md step 7). Default: these lines are candidates, checked against the abstract on the day.
