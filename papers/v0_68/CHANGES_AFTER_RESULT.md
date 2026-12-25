# v0.68: every change of wording made after the result was known

The text for every registered outcome was committed at `94eb51c9`, 13:51 UTC on December 23, 2026, before the first request (14:26 UTC). A script picked the versions that fit the verdicts. After that, the passages below changed, in two rounds on the same day: once with the result, and once after an independent check by a separate session of Claude, which is not a person. Where a passage changed twice, the last wording is shown. No verdict and no number of the scorer changed. Names in double braces stand for printed numbers.

## Paper

**1. Abstract.** Why: a figure of zero, a decimal of hours or a repeated name read badly.

Before:

> in one window of {{hours}} hours

After:

> in one window of three hours

**2. Abstract.** Why: correction from the independent check of the result by a separate session of Claude; the weakest point belongs in the abstract.

Before:

> The claim covers these six models

After:

> The size of the drop is uncertain. Counting only the first five names of each answer, a check made after the result, gives {{f5}} ({{f5_lo}} to {{f5_hi}}). The claim covers these six models

**3. 1.** Why: the open reference was looked up on December 23, 2026.

Before:

> One varies the persona of the buyer and the reasoning effort (arXiv:2605.30207) [REF TO VERIFY: authors and title]. Another repeats the same queries over hours to weeks (arXiv:2610.19608) [REF TO VERIFY: authors and title].

After:

> One varies the persona of the buyer and the reasoning effort (Jack et al., 2026). Another repeats the same questions to one vendor's model over hours to weeks (Żatuchin, 2026).

**4. 1.** Why: the open reference was looked up on December 23, 2026.

Before:

> Evertune reported in March 2026 that a new small GPT model recommended about 37% fewer brands than the one before it [REF TO VERIFY: page address]. Pixelmojo scored one brand on an old and a new GPT model in October 2026 and found a difference of 4 points or less [REF TO VERIFY: page address].

After:

> One reports that GPT-5.4 mini recommended 37% fewer brands than GPT-5 mini, and gives no settings (Robinson, 2026). The other scored one brand three times on GPT-4o mini and on GPT-6 Luna and found differences of 4 points or less (Pilapil, 2026).

**5. References.** Why: the open reference was looked up on December 23, 2026.

Before:

> Malthouse, E., Lee,

After:

> Jack, W., Lehman, N., Maloney, K., & Xu, S. (2026). Persona conditioning of brand recommendations in retrieval-augmented commercial chat: A prominence-stratified cross-provider audit. *arXiv preprint* arXiv:2605.30207.
> 
> Malthouse, E., Lee,

**6. References.** Why: the open reference was looked up on December 23, 2026.

Before:

> Steenkamp, J.-B. E. M., & Baumgartner, H. (1998). Assessing

After:

> Pilapil, L. (2026, October 16). Why Radar scores may move after our ChatGPT model change. *Pixelmojo*. Read on December 23, 2026, at <https://www.pixelmojo.io/blogs/radar-chatgpt-model-change-gpt-6-luna-scores>
> 
> Robinson, W. (2026, March 19). ChatGPT gets pickier: GPT-5.4 mini recommends 37% fewer brands. *Evertune*. Read on December 23, 2026, at <https://www.evertune.ai/resources/insights-on-ai/chatgpt-gets-pickier-gpt-5-4-mini-recommends-37-percent-fewer-brands>
> 
> Steenkamp, J.-B. E. M., & Baumgartner, H. (1998). Assessing

**7. References.** Why: the open reference was looked up on December 23, 2026.

Before:

> *Organizational Research Methods, 3*(1), 4-70.

After:

> *Organizational Research Methods, 3*(1), 4-70.
> 
> Żatuchin, D. (2026). Forecasting brand mentions in LLM answers: Frozen predictions evaluated from hours to weeks. *arXiv preprint* arXiv:2610.19608 (version 2).

**8. Abstract.** Why: the main secondary result was missing from the short text.

Before:

> The score was {{pt_size}} points higher

After:

> How often a brand is named, a simpler count, mostly kept its order across the change ({{across_i}}, {{across_lo_i}} to {{across_hi_i}}, over {{n_i}} brands). The score was {{pt_size}} points higher

**9. 2.9.** Why: a fact that could not be known before the answers.

Before:

> The scorer ran once. The text of this paper was written for every registered outcome before any answer existed, and a script chose among the versions from the scorer's file and filled in the numbers.

After:

> One request of the third round timed out and was sent again at the end. The scorer ran once.
> 
> The text of this paper was written for every registered outcome before any answer existed, and a script chose among the versions from the scorer's file and filled in the numbers. Its two commits, `e8f5ef23` (13:47 UTC) and `94eb51c9` (13:51 UTC), are named in the record of deviations (Entry 4), which was committed before the first request. The wording changed after the result in the places listed in `CHANGES_AFTER_RESULT.md`, each with its reason. The two further readings of Section 3.6 were declared in Entry 3. Their code was committed before the answers were coded. A second program, committed before the first request, gives the same figures.

**10. 3.1.** Why: a figure of zero, a decimal of hours or a repeated name read badly.

Before:

> Of the 2,520 answers planned, {{n_answers}} count and {{n_missing}} are missing.

After:

> All {{n_answers}} answers planned were collected, and all count.

**11. 3.1.** Why: a figure of zero, a decimal of hours or a repeated name read badly.

Before:

> The output limit cut {{cut_total}} answers, below 5% for every model.

After:

> No answer was cut by the output limit.

**12. 3.2.** Why: the blind text spoke of what the questions alone give, and the independent check showed how far that figure can be read.

Before:

> The observed {{across_s}} cannot be told apart from that (p {{null_p}}). What carries over could be the questions alone.

After:

> The observed {{across_s}} gives no sign that anything carried over beyond the questions and how often each brand comes up in them. It is not shown to be lower than that average either. The gap is {{gap}}, with a 95% interval from {{gap_lo}} to {{gap_hi}} when the brands are drawn again as well (post hoc). The comparison was planned without a verdict, and it does not say what caused the drop.

**13. 3.2.** Why: 0.73 less 0.30 is printed as 0.44.

Before:

> Table: The registered tests. Repeat and across are mean rank correlations; brackets hold 95% intervals.

After:

> Table: The registered tests. Repeat and across are mean rank correlations; brackets hold 95% intervals. Each figure is rounded from its full value, so a drop can differ by 0.01 from the two figures beside it.

**14. 3.3.** Why: the blind sentence claimed more than the study shows; correction from the independent check of the result by a separate session of Claude.

Before:

> Asked again, the same models give the order by inclusion at {{again_i}}, so the change of models costs it {{drop_i}} (95% interval {{drop_lo_i}} to {{drop_hi_i}}).

After:

> Asked again, the same models give the order by inclusion at {{again_i}}. The change of models therefore costs this order something too, {{drop_i}} (95% interval {{drop_lo_i}} to {{drop_hi_i}}), about a third of what it costs the score. The figure of {{across_i}} includes 12 brands that none of the six models ever named. Without them it is {{inc100}} (post hoc).

**15. 3.3.** Why: a fact that could not be known before the answers.

Before:

> so the table also shows how closely each follows the inclusion rate.

After:

> so the table also shows how closely each follows the inclusion rate. On this set kappa and AC1 lose less than the score does, and their intervals still lie above zero.

**16. 3.6.** Why: asked for by the coordinating session after the result: the plain wording, or one sentence on each re-analysis.

Before:

> (nothing)

After:

> ## 3.7 Two registered re-analyses of these answers
> 
> Two other registrations used the same answers for questions of their own. The tags of both were on GitHub before the first request, the second by about one minute. The second one's copy at OSF arrived 16 to 19 minutes after that request, so it shows only that the text was fixed before the answers were committed, coded and scored. The first (`v1.38-prereg-r1`) asked whether brands that stood higher in long lists are named more here than others with the same past naming rate. It is undetermined (partial rank correlation {{r38}}, 95% interval {{r38_lo}} to {{r38_hi}}, over {{r38_n}} brands), and none of the {{r38_never}} brands never named before was named by the newest models. The second (`v1.39-prereg-r1`) asked whether each brand's jump in naming rate between the generations, seen in earlier waves, comes back with matched settings. It is confirmed, as the archive led us to expect (correlation {{r39}}, 95% interval {{r39_lo}} to {{r39_hi}}). Its second test is confirmed too, again as the archive led us to expect. A brand's own earlier jump, in place of its category's average, makes the average miss in guessing the newest rate {{r39_gain}} smaller (95% interval {{r39_gain_lo}} to {{r39_gain_hi}}). A simpler number does better. The newest models' earlier rate, taken as it stood, misses by {{miss_new}} points, and the older rate plus the brand's own jump by {{miss_own}}.
> 
> ## 3.8 An independent check, and the weakest point
> 
> A separate session of Claude, which had written none of the code, checked the result. It is the same model that wrote the study, and no person took part. It wrote its own statistics, which give every registered estimate again, and its own name finder, which gives the same verdicts and a drop of 0.40. It also read the names counted in 175 answers drawn at random, searched all the answers for the errors it found, and tried other explanations. The figures below were computed again for this paper. All are post hoc.
> 
> **Coding errors do not make the result.** The errors lean towards the older models (Section 5, item 8). Correcting all of them makes the drop larger: {{fix}} (95% interval {{fix_lo}} to {{fix_hi}}) in place of {{fix_was}}.
> 
> **The weakest point is the size of the drop.** When only the first five names of each answer count, the drop is {{f5}} (95% interval {{f5_lo}} to {{f5_hi}}) on {{f5_n}} brands. The same {{f5_n}} brands give {{f5_all}} with every name counted. With the first four names it is {{f4}} ({{f4_lo}} to {{f4_hi}}) on {{f4_n}} brands. The drop stays above zero each time, and part of its size may sit in names that come late in an answer.

**17. 4.** Why: the blind sentence was hard to follow.

Before:

> The loss shows on both measures. The models name brands about equally often in another pattern, and they do so in answer to other questions.

After:

> The loss shows on both measures. Which brands the models name evenly changed, and so did the brands on which they agree question by question.

**18. 4.** Why: a fact that could not be known before the answers.

Before:

> The settings alone cannot explain it.

After:

> The settings alone cannot explain it. The answers of December 3, given with the earlier settings, also agree with the present ones about as well as these agree among themselves (Section 3.5).

**19. 4.** Why: a fact that could not be known before the answers.

Before:

> At Google the change is also one from a small model to a large one.

After:

> At Google the change is also one from a small model to a large one, and the drop remains without Google's models (Table 6).

**20. 4.** Why: the blind sentence claimed more than the study shows; asked for by the coordinating session after the result: the plain wording, or one sentence on each re-analysis.

Before:

> How often a brand is named kept its order across the change, at {{across_i}}, and it is the steadier number for tracking.

After:

> In plain words, the order by how often AI names a brand mostly carried over ({{across_i}}, against {{again_i}} asked again). The order by how evenly the models name it mostly did not ({{across_s}} against {{again_s}}). Readings of Consistency from before and after such a change should not be compared. How often a brand is named is the steadier number for tracking, and single brands still jumped (Section 3.7). A rate from before the change should not be set beside one from after it unless both sets of models were asked side by side.

**21. 5.** Why: no brand was in this position.

Before:

> A brand without a score cannot lose one. A few brands that are named almost every time have no score either, because the ratio cannot be computed for them.

After:

> A brand without a score cannot lose one.

**22. 5.** Why: correction from the independent check of the result by a separate session of Claude.

Before:

> **Nobody read the answers.** Rules found the names on a list. A brand written in a way that nobody listed is missed in both generations.

After:

> **No person read the answers.** Rules found the names on a list, and they erred. "MAC" alone was not counted, as the registration says, and this happened more in the older models' answers ({{mac_o}}, all from Claude Opus 4.5) than in the newest ({{mac_n}}). "L'Oréal" alone was missed in {{lor_o}} and {{lor_n}}. Henry Ford was counted as Ford in {{ford}} answers of Gemini 4 Carbon, and "a patron of the arts" as Patrón in one of Gemini 2.5 Flash-Lite. Correcting all of it makes the drop larger ({{fix}}, 95% interval {{fix_lo}} to {{fix_hi}}, post hoc).

**23. 5.** Why: the open reference was looked up on December 23, 2026.

Before:

> Some outside studies are described from their abstracts or from press reports.

After:

> Some outside studies are described from their abstracts, from summaries of their pages or from press reports.

**24. Use of AI tools.** Why: correction from the independent check of the result by a separate session of Claude.

Before:

> No person checked the code. {{author_read}}

After:

> A further session, which had written none of it, checked the result (Section 3.8). No person checked the code. {{author_read}}

**25. Figure 2.** Why: correction from the independent check of the result by a separate session of Claude.

Before:

> Only brands with a score in every round are shown.](

After:

> Only brands with a score in every round are shown. MAC stands where the registered coding puts it, at 79 and 81; corrected, it would stand at {{mac_so}} and {{mac_sn}} (Appendix).](

**26. Appendix.** Why: correction from the independent check of the result by a separate session of Claude.

Before:

> The table describes what the models said and is no statement about any company or its products.
> 
> §

After:

> The table describes what the models said and is no statement about any company or its products.
> 
> **MAC has two rows.** The registered coding does not count "MAC" alone, which one older model writes in nearly every makeup answer. The first row is as registered, and the second counts it (post hoc). The same check would move no other brand's share of answers by more than {{other_max}} points.
> 
> §

**27. 5.** Why: a figure of zero, a decimal of hours or a repeated name read badly.

Before:

> Four rounds within {{hours}} hours measure

After:

> Four rounds within three hours measure

**28. Appendix.** Why: no brand was in this position.

Before:

> It had fewer than six mentions there, or it was named in every answer of two of the three runs, where the ratio does not exist.

After:

> It had fewer than six mentions there.

## Report

**1. Title.** Why: the author's approved title, December 23, 2026.

Before:

> New AI models, new brand order. Start your baseline again

After:

> When the AI changes, one brand score mostly holds and the other doesn’t

**2. Front page.** Why: asked for by the coordinating session after the result: the plain wording, or one sentence on each re-analysis; correction from the independent check of the result by a separate session of Claude.

Before:

> The models moved it.

After:

> How often AI names a brand mostly carried over. How evenly mostly didn’t.

**3. Front page, first figure.** Why: the third figure is now about another count, so the first has to name its own.

Before:

> Match in brand order, older against newest models

After:

> Match in order on Consistency, older against newest models

**4. Front page, third figure.** Why: the front page speaks of both counts and showed only one; the number of brands stands under the chart.

Before:

> {{n_s}} | Brands with a score every time | Of 112 on our lists

After:

> {{across_i}} | The same match, on how often a brand is named | Older against newest models, 112 brands

**5. What we found.** Why: the blind text spoke of what the questions alone give, and the independent check showed how far that figure can be read.

Before:

> The difference is {{drop_s}} (95% interval {{drop_lo_s}} to {{drop_hi_s}}).

After:

> The difference is {{drop_s}} (95% interval {{drop_lo_s}} to {{drop_hi_s}}). We see no sign that anything carried over beyond the questions and how often each brand comes up.

**6. What we found.** Why: the blind sentence claimed more than the study shows.

Before:

> <b>How often a brand is named carries over.</b> By that simpler count the match between older and newest models is {{across_i}} (95% interval {{across_lo_i}} to {{across_hi_i}}). It’s the steadier number to track.

After:

> <b>How often a brand is named mostly carries over.</b> By that simpler count the match between older and newest models is {{across_i}} (95% interval {{across_lo_i}} to {{across_hi_i}}), against {{again_i}} when we ask again. It’s the steadier number to track, though single brands still jumped.

**7. What we found.** Why: correction from the independent check of the result by a separate session of Claude.

Before:

> <b>The order changes with the models.</b>

After:

> <b>The order mostly didn’t carry over.</b>

**8. What we found.** Why: correction from the independent check of the result by a separate session of Claude.

Before:

> The newest models put them in another one ({{across_s}}).

After:

> Older and newest models match at {{across_s}}.

**9. How firm it is.** Why: correction from the independent check of the result by a separate session of Claude.

Before:

> The rules were public before we asked.

After:

> <b>The weakest point is the size.</b> If only the first five names of each answer count, the difference is {{f5}} (95% interval {{f5_lo}} to {{f5_hi}}). We checked that after the result. No person checked our work. A separate Claude session did: every result held, and fixing the naming errors it found makes the difference larger ({{fix}}). The rules were public before we asked.

**10. What to do.** Why: asked for by the coordinating session after the result: the plain wording, or one sentence on each re-analysis.

Before:

> When your provider replaces its models, start a new baseline for Consistency. Don’t join the old line to the new one.

After:

> When your provider replaces its models, start a new baseline for Consistency. Don’t compare readings from before and after.

**11. Table page.** Why: no difference is below zero.

Before:

> A difference below zero means that the match was a little better across.

After:

> (taken out)

**12. Table page, note.** Why: a correction asked for by the check before publication, December 23, 2026.

Before:

> The paper has a table with every brand.

After:

> The paper will have a table with every brand.

**13. Disclosures.** Why: a fact that could not be known before the answers.

Before:

> drafted this brief before any answer existed.

After:

> drafted this brief before any answer existed. A few sentences changed after the result and are listed with the paper.

## Site page

**1. Two lines.** Why: correction from the independent check of the result by a separate session of Claude.

Before:

> The newest models put the brands in another order on Consistency, more than asking twice does ({{across_s}} against {{again_s}}, where 1 is the same order).

After:

> The order of brands on Consistency mostly didn’t carry over from the older to the newest ({{across_s}} against {{again_s}} when I ask the same models twice, where 1 is the same order).

**2. Two lines.** Why: asked for by the coordinating session after the result: the plain wording, or one sentence on each re-analysis.

Before:

> If your provider replaces its models, start a new baseline for Consistency.

After:

> The order by how often AI names a brand mostly did ({{across_i}} against {{again_i}}). Don’t compare Consistency from before and after the models are replaced. Start a new baseline.

**3. In short.** Why: a figure of zero, a decimal of hours or a repeated name read badly.

Before:

> in {{hours}} hours.

After:

> in three hours.

**4. In short.** Why: the main secondary result was missing from the short text.

Before:

> so the test is confirmed.

After:

> so the test is confirmed. How often a brand is named, a simpler count, held up better: {{across_i}} between older and newest models (95% interval {{across_lo_i}} to {{across_hi_i}}), against {{again_i}} asked again.

**5. In short.** Why: correction from the independent check of the result by a separate session of Claude.

Before:

> It doesn’t show what in the newer models matters

After:

> The weakest point is the size: if I count only the first five names of each answer, the difference is {{f5}} ({{f5_lo}} to {{f5_hi}}), checked after the result. No person checked the work. A separate Claude session did, and every result held. The study doesn’t show what in the newer models matters

**6. In short.** Why: a slip of grammar in the blind text.

Before:

> It covers these six models and for the {{n_s}} brands

After:

> The main test covers these six models and the {{n_s}} brands

**7. Under the table.** Why: no difference is below zero.

Before:

> A difference below zero means that the match was a little better across the change.

After:

> (taken out)

**8. If your brand isn’t in the table.** Why: no brand was in this position.

Before:

> at least six times in a round, and it can be missing for a few that AI names almost every time.

After:

> at least six times in a round.

## The final report

The author's statement replaced its placeholder, and the report says that the paper is being finished and isn't public yet. December 23, 2026.

## Figures

Three changes to layout and none to data. In Figure 1 of the paper the numbers on the right were moved apart. In Figure 2 a name moves to the left of its dot when another dot is in the way. The note under the report's first chart says that the brands are those with a Consistency score.

## Draft r2 of the paper, December 23, 2026

Draft r1 is commit `a7c168b9`. A separate session of Claude read it cold, as a journal reviewer would, and another computed the reviewer's figures again from the committed answers with code of its own (`recompute_r2_v0_68.py`) and revised the text. No person took part. Everything computed for r2 is labeled post hoc. Edits are listed in the order of the paper.

The main text, from the abstract to the end of Section 6, went from 5,549 words to 4,435 (20% shorter, tables counted). No registered label, number or rule changed.

**r2.1. Why:** the draft has a number and a supplement.

*Before:*

> DRAFT, 23 December 2026. Text not yet approved by the author.

*After:*

> DRAFT r2, 23 December 2026. Text not yet approved by the author.\\
> Tables S1 to S5 and Figure S1 are in the supplement.

**r2.2. Why:** asked for by the cold review: the abstract compared drops on different brands, left out the questions-only figure and claimed more than two sets of models allow.

*Before:*

> Companies now score brands by how AI models name them, and the models are replaced every few months. This pre-registered study asks whether the order of brands on one such score depends on the models that answer. Consistency runs from 0 to 100 and says how evenly a set of models names a brand. Earlier comparisons changed the settings, the number of answers and the date together with the models. Here three older and three newest models, one of each per vendor, answered the same 30 questions twelve times each, with the same settings and in one window of three hours. Four rounds show how much the order moves when nothing changes. H1 is confirmed. Brand order agrees at 0.78 between two askings of the same models and at 0.35 between the older and the newest ones, over 51 brands, a drop of 0.43 (95% interval 0.19 to 0.68). Changing the models reordered brands beyond what asking again does. On agreement question by question (Fleiss' kappa) the drop is 0.44 (0.26 to 0.62), confirmed under a rule of its own. How often a brand is named, a simpler count, mostly kept its order across the change (0.82, 0.72 to 0.88, over 112 brands). The score was 5.1 points higher on the newest models on average (2.8 to 7.6), which carries no verdict. The size of the drop is uncertain. Counting only the first five names of each answer, a check made after the result, gives 0.20 (0.05 to 0.34). The claim covers these six models and brands named at least six times in every round. A series of scores should start again when the models behind it are replaced.

*After:*

> Companies score brands by how AI models name them, and the models are replaced every few months. This pre-registered study asks whether the order of brands on one such score depends on the models that answer. Consistency runs from 0 to 100 and says how evenly a set of models names a brand. Three older and three newest models, one of each per vendor, answered the same 30 questions twelve times each, with the same settings sent and within three hours. The main hypothesis is confirmed. Over the 51 brands with a score in every round, brand order agrees at 0.78 between two askings of the same models and at 0.35 between the two sets, a drop of 0.43 (95% interval 0.19 to 0.68). The shared questions alone would give an agreement of about 0.43, more than the 0.35 observed, so there is no sign that the pattern of which model names which brand carried over. How often a brand is named kept most of its order: 0.82 over 112 brands, against 0.97 when asked again. The size of the drop is uncertain and depends on the brands and names that are counted. The result describes two particular sets of three models. In a check made after the result, a change of one model within the older generation moved the order too. The study does not show that either measure predicts sales. Readings of Consistency from before and after a change of models should not be compared.

**r2.3. Why:** shorter; nothing that carries a result is lost (Introduction: the opening).

*Before:*

> A brand manager reads two reports, one from last spring and one from this winter. Her brand has fallen from third to ninth place in its category on a score of how AI assistants treat it. She did nothing different, and neither did her rivals as far as she knows. In the meantime the models behind the report were replaced. The question is whether her brand moved or the instrument did.

*After:*

> A brand manager reads two reports, one from spring and one from winter. Her brand has fallen from third to ninth place on a score of how AI assistants treat it. In the meantime the models behind the report were replaced. The question is whether her brand moved or the instrument did.

**r2.4. Why:** a gap found by the cold review; the wording follows the abstracts, which were opened on December 23, 2026.

*Before:*

> A score built on such answers inherits that.

*After:*

> A score built on such answers inherits that. Gao et al. (2025) tested 31 commercial services that offered four open models, and 11 gave answers that differed from those of the maker's own version. In Kim et al. (2025), large and accurate models tend to err on the same items even across vendors, so agreement between models depends on the set chosen. Brand research has met the problem with people. Part of the low stability of what consumers associate with brands comes from the way they are asked (Dolnicar & Rossiter, 2008).

**r2.5. Why:** shorter; nothing that carries a result is lost (Introduction: program history).

*Before:*

> The program took this as a warning and advised a new baseline when the models change.

*After:*

> (taken out)

**r2.6. Why:** shorter; nothing that carries a result is lost (Introduction: the gap).

*Before:*

> Two outside readings of that work found a gap in it.^[The two readings were made by AI models from other vendors, at the author's request.] The older models had been asked once per question, some of them at temperature 0 and with short limits on the answer. The newest ones had been asked three times, with the vendors' defaults and a much higher limit. The number of models was different, and so were the dates. Any of these could have moved the brands.

*After:*

> Those comparisons could not say why. The settings, the number of answers, the number of models and the dates had changed together with the models.^[Two readings made by AI models from other vendors, at the author's request, pointed this out.]

**r2.7. Why:** asked for by the cold review of December 23, 2026 (Introduction: what is held equal).

*Before:*

> The present study changes the models and nothing else.

*After:*

> The present study changes the set of models and holds the questions, the settings sent, the number of answers and the dates equal.

**r2.8. Why:** shorter, and it claimed more than two sets of models allow.

*Before:*

> The effect of the models is what is left after that.

*After:*

> (taken out)

**r2.9. Why:** the nearest outside work, found by the literature check of December 23, 2026, was missing; each figure was read on the preprint's own page. Their agreement figures use another scale and are not set beside ours.

*Before:*

> Little published work bears on the question. Audits of AI answers about brands compare current models with one another (Malthouse et al., 2026). One varies the persona of the buyer and the reasoning effort (Jack et al., 2026). Another repeats the same questions to one vendor's model over hours to weeks (Żatuchin, 2026). In a widely reported test, the same question seldom returned the same list twice (Goodwin, 2026). Two company pages come closer to a comparison of generations. One reports that GPT-5.4 mini recommended 37% fewer brands than GPT-5 mini, and gives no settings (Robinson, 2026). The other scored one brand three times on GPT-4o mini and on GPT-6 Luna and found differences of 4 points or less (Pilapil, 2026). No study was found that asks two generations from several vendors the same brand questions in one window, repeats each, and compares the order of many brands. The search was short.

*After:*

> Little published work bears on the question. Audits of AI answers about brands compare current models (Malthouse et al., 2026), vary the persona of the buyer (Jack et al., 2026) or repeat questions to one vendor's model over hours to weeks (Żatuchin, 2026a). The same question seldom returns the same list twice (Goodwin, 2026). One company page reports 37% fewer recommended brands with a newer model and gives no settings (Robinson, 2026). Another finds differences of 4 points or less for one brand (Pilapil, 2026).
>
> Two preprints of December 2026 come closest. Kumar and Kumari (2026), who sell a tracker of this kind, asked two versions of Claude about 360 brands on the same three days. Brand order agreed less between the versions than between two runs of one version. In Żatuchin (2026b), the past answers of one Gemini model predicted brand mentions in its successor better than two measures of brand memory did. Each stays within one vendor and looks at how often a brand is named. No study was found that changes the models of several vendors at once, or that tests a score of how evenly models name a brand. The search was short.

**r2.10. Why:** shorter; nothing that carries a result is lost (2.1: the models).

*Before:*

> Claude Opus 4.5 and GPT-4o were the larger models of their vendors in the program's first set. Gemini 2.5 Flash-Lite was Google's smaller one. Its larger sibling, Gemini 2.5 Flash, could not be used, because requests for it had been answered by another model since early December. "Newest" means the models that the program uses now. OpenAI had released a later model by the time of the study.
>
> A model name on a vendor's list does not prove which model answers. Before the first question each model therefore received one neutral prompt, and the name on the answer was read. The study would not start with a seat that nobody could fill. During the collection an answer counted only if it carried the name of the model that was asked for.

*After:*

> Claude Opus 4.5 and GPT-4o were the larger models of their vendors in the program's first set, and Gemini 2.5 Flash-Lite was Google's smaller one. Requests for its larger sibling were being answered by another model. "Newest" means the models that the program uses now, and OpenAI had released a later one by the time of the study. An answer counted only if it carried the name of the model that was asked for.

**r2.11. Why:** shorter; the detail is in the supplement.

*Before:*

> Requests had to leave within 72 hours of the first.

*After:*

> (taken out)

**r2.12. Why:** shorter.

*Before:*

> That belongs to the model and was not matched.

*After:*

> This was not matched.

**r2.13. Why:** shorter.

*Before:*

> Both Claude models were asked through the vendor's batch service and the others live, so the way of asking differs between vendors and not between generations.

*After:*

> Both Claude models were asked through the vendor's batch service and the others live.

**r2.14. Why:** a gap or an unclear point found by the cold review (2.4: the ratio cannot be repeated as described (undefined runs, the 9)).

*Before:*

> It is averaged over the three runs of a round.

*After:*

> It does not exist in a run where the three models name the brand in every question or in none. It is averaged over the runs where it exists, and two of the three are needed. Its largest value with three models and six questions is 9.

**r2.15. Why:** shorter; nothing that carries a result is lost (2.4: why the score is primary).

*Before:*

> The score is the primary measure because it is the number whose comparability is in question. A brand without a score has nothing to carry over. The ratio and kappa exist for more brands and have tests of their own.

*After:*

> The score is the primary measure because it is the number whose comparability is in question.

**r2.16. Why:** shorter; nothing that carries a result is lost (2.5: a repeated explanation).

*Before:*

> Each correlation compares three runs of three models with three runs of three models. The two kinds differ only in whether the models are the same.

*After:*

> (taken out)

**r2.17. Why:** names the known idea behind the measure, as the cold review asked, in fewer words.

*Before:*

> The geometric mean is used because one generation may be noisier than the other. With the same order underneath, two sets of unequal noise agree at the geometric mean of their own reliabilities, and a plain mean would show a drop where there is none.

*After:*

> The geometric mean is used because one generation may be noisier than the other, and a plain mean would then show a drop where there is none. The reasoning is that of the correction for attenuation (Spearman, 1904).

**r2.18. Why:** shorter.

*Before:*

> Without a word of its own it would confirm and falsify the hypothesis at once.

*After:*

> (taken out)

**r2.19. Why:** asked for by the cold review of December 23, 2026 (2.6: which interval, and what it leaves fixed).

*Before:*

> All intervals are 95% bootstrap intervals from 10,000 draws of the brands within category.

*After:*

> All intervals are 95% percentile bootstrap intervals from 10,000 draws of the brands within category, with the ranks taken again in each draw. They hold the six models and the questions fixed.

**r2.20. Why:** shorter.

*Before:*

> The bar of 0.10 is a judgment that rests on simulation. A world in which one brand in four loses its pattern gives a drop of about 0.12 on the score, and falsified has to mean less than that. The same reasoning gives 0.15 for kappa. The bars were chosen after the earlier, confounded comparisons had been seen and before any answer of this study.

*After:*

> The bar of 0.10 is a judgment that rests on simulation. A world in which one brand in four loses its pattern gives a drop of about 0.12, and falsified has to mean less than that. The bar of 0.15 for kappa follows the same reasoning. Both were chosen after the earlier, confounded comparisons had been seen and before any answer of this study.

**r2.21. Why:** shorter; the table moved to the supplement.

*Before:*

> Answers were simulated from naming rates in the program's archive and put through the locked statistics.
>
> Table: What H1 says in simulated worlds (400 each). The small-change outcome came out in 1% of worlds or fewer and is not shown.
>
> | Simulated world | Drop | Confirmed | Undetermined | Falsified |
> |:-------------------------------------------------|---:|---:|---:|---:|
> | Nothing changes | 0.00 | 1% | 13% | 86% |
> | Nine brands in ten keep their pattern | 0.04 | 7% | 47% | 46% |
> | Three brands in four keep it | 0.12 | 34% | 56% | 10% |
> | Half of the brands keep it | 0.27 | 84% | 16% | 0% |
> | All of the change seen in the archive comes from the models | 0.41 | 100% | 0% | 0% |
> | No brand keeps its pattern | 0.65 | 100% | 0% | 0% |
>
> The design can tell no change from a large one. It cannot settle a modest one. Kappa is more sensitive: when three brands in four keep their pattern, its test confirms in 80% of worlds.

*After:*

> Answers were simulated from naming rates in the program's archive and put through the locked statistics, 400 worlds each. When nothing changes, H1 is falsified in 86% of worlds and confirmed in 1%. When three brands in four keep their pattern, H1 is confirmed in 34%, and when half of them do, in 84% (Table S1). The design can tell no change from a large one, and it cannot settle a modest one.

**r2.22. Why:** shorter; nothing that carries a result is lost (2.8: coding).

*Before:*

> Rules decide which brands an answer names. No person and no model does. The rules are those of the program's last waves with the additions of a later check (González Castro, 2026f), which found names written in other typography and short forms that point to one brand. Accents, apostrophes and trademark signs are normalized first. The same code reads both generations.

*After:*

> Rules decide which brands an answer names, and no person or model does. They are those of the program's last waves with the additions of a later check for other spellings and short forms (González Castro, 2026f).

**r2.23. Why:** shorter; the detail is in the supplement. No answer was missing.

*Before:*

> An empty answer is asked for once more and then counts as missing. A question that one of the three models leaves unanswered in a run is dropped from that run for all three.

*After:*

> (taken out)

**r2.24. Why:** shorter; nothing that carries a result is lost (2.9: order of events).

*Before:*

> Two reviews and a check of declared ties had led to changes before the lock, and the registration lists them. The answers were collected on 23 December 2026 (UTC), at a cost of \$40.55. The first request left at 14:26 and the last answer came at 17:26 (UTC). One request of the third round timed out and was sent again at the end. The scorer ran once.
>
> The text of this paper was written for every registered outcome before any answer existed, and a script chose among the versions from the scorer's file and filled in the numbers. Its two commits, `e8f5ef23` (13:47 UTC) and `94eb51c9` (13:51 UTC), are named in the record of deviations (Entry 4), which was committed before the first request. The wording changed after the result in the places listed in `CHANGES_AFTER_RESULT.md`, each with its reason. The two further readings of Section 3.6 were declared in Entry 3. Their code was committed before the answers were coded. A second program, committed before the first request, gives the same figures.

*After:*

> Two reviews and a check of declared ties had led to changes before the lock, which the registration lists. The answers were collected the same day within three hours, at a cost of \$40.55, and the scorer ran once. The text of this paper was drafted for every registered outcome before any answer existed (record of deviations, Entry 4). Wording changed after the result is listed with its reasons in the repository.

**r2.25. Why:** shorter; nothing that carries a result is lost (3.1: the answers).

*Before:*

> All 2,520 answers planned were collected, and all count. Every counted answer came from the model that was asked for, as far as the vendors' own labels tell. No answer was labeled with another model's name. No stand-in was needed. The older models of every test are Claude Opus 4.5, GPT-4o and Gemini 2.5 Flash-Lite, and the newest are Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon. All four rounds were complete.
>
> Answers that name no listed brand, refusals among them, count as naming none of them. There were 49 in all (Claude Fable 5.2 2, Claude Opus 4.5 6, Gemini 2.5 Flash-Lite 13, Gemini 4 Carbon 0, GPT-4o 8, GPT-4o mini 10 and GPT-6 Astra 10), below 5% for every model. No answer was cut by the output limit.

*After:*

> All 2,520 answers planned were collected and count, each labeled with the model that was asked for. No stand-in was needed and no answer was cut by the output limit. Answers that name no listed brand, refusals among them, count as naming none. There were 49, below 5% for every model.

**r2.26. Why:** shorter; nothing that carries a result is lost (3.2: the rule is in Table 2).

*Before:*

> The interval lies above zero and its upper end is at or above 0.10.

*After:*

> (taken out)

**r2.27. Why:** shorter.

*Before:*

> With settings, number of models, number of answers and dates held equal, changing the models reordered brands

*After:*

> Changing the models reordered brands

**r2.28. Why:** shorter; nothing that carries a result is lost (3.2: a sentence that repeats Section 2.5).

*Before:*

> Repeat agreement is the geometric mean of the two, which is what two askings would show if the order were the same and one generation were simply noisier.

*After:*

> (taken out)

**r2.29. Why:** shorter.

*Before:*

> Leaving out one question of every category at a time, the drop runs from 0.29 to 0.42.

*After:*

> Without one question of every category at a time, the drop runs from 0.29 to 0.42.

**r2.30. Why:** asked for by the cold review of December 23, 2026 (3.2: what carried over).

*Before:*

> The questions alone would give some agreement, because they bring up the same brands in both generations. With the newest models' names dealt out again at random within each question and run, agreement across the change averages 0.43 (95th percentile 0.48). The observed 0.35 gives no sign that anything carried over beyond the questions and how often each brand comes up in them. It is not shown to be lower than that average either. The gap is 0.08, with a 95% interval from −0.02 to 0.21 when the brands are drawn again as well (post hoc). The comparison was planned without a verdict, and it does not say what caused the drop.

*After:*

> **What carried over.** The questions alone give some agreement, because they bring up the same brands with any model. When the newest models' names are dealt out again at random among the three models, within each question and run, agreement across the change averages 0.43 (95th percentile 0.48). The observed 0.35 is no higher. The data therefore give no sign that the pattern of which model names which brand carried over. The shortfall of 0.08 may be chance (95% interval −0.02 to 0.21, post hoc). The comparison was planned without a verdict.

**r2.31. Why:** shorter.

*Before:*

> It has to be read beside 0.78, about the most that these data allow.

*After:*

> About 0.78 is the most that these data allow.

**r2.32. Why:** shorter; Table 3 has the figures.

*Before:*

> H3 is confirmed on question-by-question agreement: the drop on kappa is 0.44 (95% interval 0.26 to 0.62), from 0.73 to 0.30 over 69 brands. H4 is confirmed on the ratio, which more brands have than the score: the drop is 0.44 (95% interval 0.25 to 0.61), from 0.71 to 0.27 over 69 brands.

*After:*

> H3 and H4 are confirmed (Table 3).

**r2.33. Why:** asked for by the cold review: naming and the score are compared on the same brands. The figures were computed again with separate code.

*Before:*

> The change of models therefore costs this order something too, 0.15 (95% interval 0.09 to 0.25), about a third of what it costs the score.

*After:*

> The change of models costs this order 0.15 (95% interval 0.09 to 0.25). On the 51 brands of H1 the order by inclusion agrees at 0.80 across the change and at 0.96 when asked again. That is a drop of 0.16 (0.07 to 0.32), against 0.43 for the score on the same brands (post hoc).

**r2.34. Why:** asked for by the cold review: kappa's drop is given on both sets. The table moved to the supplement.

*Before:*

> The tests rest on different sets of brands. Table 5 puts the measures on one set, the 49 brands that have all of them in every round. On one set the score and the ratio give the same drop, because one is the other turned round. Kappa falls when a brand is named rarely or nearly always (Feinstein & Cicchetti, 1990), and AC1 (Gwet, 2008) has the opposite habit, so the table also shows how closely each follows the inclusion rate. On this set kappa and AC1 lose less than the score does, and their intervals still lie above zero.
>
> Table: Four measures on one set of brands. The last column is the rank correlation of each measure with the inclusion rate, from the lowest to the highest round. No row carries a verdict.
>
> | Measure | Drop | With inclusion |
> |:------------------------------|:-----------------------------|:-----------------------------|
> | Score | 0.44 (0.20 to 0.71) | −0.19 to 0.19 |
> | Ratio | 0.44 (0.20 to 0.71) | −0.19 to 0.19 |
> | Kappa | 0.25 (0.12 to 0.39) | −0.32 to 0.00 |
> | AC1 | 0.25 (0.10 to 0.42) | −0.25 to 0.05 |

*After:*

> The tests rest on different sets of brands. On the 49 brands that have every measure, the drop is 0.44 (0.20 to 0.71) for the score, 0.25 (0.12 to 0.39) for kappa and 0.25 (0.10 to 0.42) for AC1, another agreement measure (Gwet, 2008). On its own 69 brands the drop on kappa is 0.44, so its size depends on the brands counted. Kappa falls when a brand is named rarely or nearly always (Feinstein & Cicchetti, 1990), and AC1 does the opposite (Table S3).

**r2.35. Why:** the table moved to the supplement.

*Before:*

> These figures rest on the brands of Table 5 and carry no verdict.

*After:*

> These figures rest on the same 49 brands and carry no verdict.

**r2.36. Why:** shorter; the figures by model are in the supplement.

*Before:*

> On the ratio, the older models' single run of December 3, made with the earlier settings, agrees with single runs of the same models now at 0.50, and single runs now agree with each other at 0.46 (65 brands). The two are close, so the settings and the weeks between moved the order little.
>
> The two generations name about as many listed brands per answer: 6.0 for the newest and 5.6 for the older models. By model the figures are Claude Opus 4.5 6.0, GPT-4o 5.1, Gemini 2.5 Flash-Lite 5.8, Claude Fable 5.2 6.6, GPT-6 Astra 5.5 and Gemini 4 Carbon 5.9. The length of the lists is no likely explanation.

*After:*

> The older models' single run of December 3, made with the earlier settings, agrees with single runs of the same models now at 0.50 on the ratio. Single runs now agree with each other at 0.46 (65 brands). The settings and the weeks between therefore moved the order little. Both sets name about as many listed brands per answer, 6.0 for the newest models and 5.6 for the older ones.

**r2.37. Why:** shorter: eight rows and the figure that repeats them moved to the supplement. The rows that the Declarations point to stay.

*Before:*

> Table: The drop on the score on parts of the data. Brackets hold 95% intervals. Only the first row carries a verdict.
>
> | Part of the data | Brands | Repeat | Across | Drop |
> |:---------------------------------------------------|---:|---:|---:|:-----------------------------|
> | The test | 51 | 0.78 | 0.35 | 0.43 (0.19 to 0.68) |
> | Without six brands with an ownership or agency tie | 47 | 0.76 | 0.35 | 0.41 (0.18 to 0.66) |
> | Without every brand with a declared tie | 32 | 0.78 | 0.36 | 0.42 (0.19 to 0.62) |
> | Without Anthropic's two models | 47 | 0.67 | 0.28 | 0.40 (0.17 to 0.63) |
> | Without OpenAI's two models | 52 | 0.57 | 0.15 | 0.42 (0.21 to 0.61) |
> | Without Google's two models | 51 | 0.76 | 0.26 | 0.50 (0.26 to 0.74) |
> | Without headphones | 43 | 0.77 | 0.32 | 0.45 (0.21 to 0.73) |
> | Without skincare | 41 | 0.78 | 0.39 | 0.39 (0.15 to 0.69) |
> | Without cosmetics | 39 | 0.77 | 0.30 | 0.47 (0.19 to 0.79) |
> | Without cars | 37 | 0.79 | 0.36 | 0.43 (0.17 to 0.73) |
> | Without premium spirits | 44 | 0.78 | 0.38 | 0.40 (0.16 to 0.66) |
> | With GPT-4o mini in OpenAI's older seat | 51 | 0.75 | 0.33 | 0.42 (0.23 to 0.62) |
> | Floor of nine mentions | 44 | 0.80 | 0.41 | 0.39 (0.14 to 0.68) |
> | Published coding | 50 | 0.76 | 0.38 | 0.38 (0.16 to 0.62) |
>
> In all 13 rows below the first, the interval reads as it does in the test. The drop runs from 0.38 to 0.50 over these rows (Figure 3).
>
> The row without every declared tie leaves out all brands that the Declarations connect with the author's employer in any way. In the rows without one vendor's models, each round has two models and a brand needs four mentions of 36. Both kinds of rows were declared before any answer existed.
>
> ![The drop on the score on parts of the data. Lines are 95% intervals. The dashed line marks 0.10. Only the first row is a test.](../../reports/figs/v68/chart_03_parts.pdf){#fig:parts width=100%}

*After:*

> Table: The drop on the score without tied brands and without one vendor. Brackets hold 95% intervals. Only the first row carries a verdict.
>
> | Part of the data | Brands | Repeat | Across | Drop |
> |:---------------------------------------------------|---:|---:|---:|:-----------------------------|
> | The test | 51 | 0.78 | 0.35 | 0.43 (0.19 to 0.68) |
> | Without six brands with an ownership or agency tie | 47 | 0.76 | 0.35 | 0.41 (0.18 to 0.66) |
> | Without every brand with a declared tie | 32 | 0.78 | 0.36 | 0.42 (0.19 to 0.62) |
> | Without Anthropic's two models | 47 | 0.67 | 0.28 | 0.40 (0.17 to 0.63) |
> | Without OpenAI's two models | 52 | 0.57 | 0.15 | 0.42 (0.21 to 0.61) |
> | Without Google's two models | 51 | 0.76 | 0.26 | 0.50 (0.26 to 0.74) |
>
> Eight more parts are in the supplement (Table S2). In all 13 the interval reads as it does in the test, and the drop runs from 0.38 to 0.50. The three rows without a vendor and the one without every declared tie were declared before any answer existed.

**r2.38. Why:** shorter; nothing that carries a result is lost (3.7: two other registrations. They answer other questions and interrupt the argument. Both results must stay public, so report them in a short note of their own.).

*Before:*

> ## 3.7 Two registered re-analyses of these answers
>
> Two other registrations used the same answers for questions of their own. The tags of both were on GitHub before the first request, the second by about one minute. The second one's copy at OSF arrived 16 to 19 minutes after that request, so it shows only that the text was fixed before the answers were committed, coded and scored. The first (`v1.38-prereg-r1`) asked whether brands that stood higher in long lists are named more here than others with the same past naming rate. It is undetermined (partial rank correlation 0.20, 95% interval −0.16 to 0.54, over 34 brands), and none of the 12 brands never named before was named by the newest models. The second (`v1.39-prereg-r1`) asked whether each brand's jump in naming rate between the generations, seen in earlier waves, comes back with matched settings. It is confirmed, as the archive led us to expect (correlation 0.91, 95% interval 0.85 to 0.95). Its second test is confirmed too, again as the archive led us to expect. A brand's own earlier jump, in place of its category's average, makes the average miss in guessing the newest rate 53% smaller (95% interval 40% to 63%). A simpler number does better. The newest models' earlier rate, taken as it stood, misses by 2.7 points, and the older rate plus the brand's own jump by 4.2.

*After:*

> (taken out)

**r2.39. Why:** asked for by the cold review: the first-names check was read across different brands, and the paper had no yardstick for a change of model. All figures computed again with separate code. The reviewer's text said that the cut of names does not lower the drop; four of six cuts do, so the sentence says both.

*Before:*

> ## 3.8 An independent check, and the weakest point
>
> A separate session of Claude, which had written none of the code, checked the result. It is the same model that wrote the study, and no person took part. It wrote its own statistics, which give every registered estimate again, and its own name finder, which gives the same verdicts and a drop of 0.40. It also read the names counted in 175 answers drawn at random, searched all the answers for the errors it found, and tried other explanations. The figures below were computed again for this paper. All are post hoc.
>
> **Coding errors do not make the result.** The errors lean towards the older models (Section 5, item 8). Correcting all of them makes the drop larger: 0.455 (95% interval 0.210 to 0.715) in place of 0.427.
>
> **The weakest point is the size of the drop.** When only the first five names of each answer count, the drop is 0.20 (95% interval 0.05 to 0.34) on 40 brands. The same 40 brands give 0.29 with every name counted. With the first four names it is 0.33 (0.09 to 0.56) on 35 brands. The drop stays above zero each time, and part of its size may sit in names that come late in an answer.

*After:*

> ## 3.7 Checks made after the result
>
> None of these figures carries a verdict. A separate session of Claude, the model that also wrote the study, checked the result with its own statistics and its own name finder. The registered estimates came out the same, and with its name finder the drop was 0.40. No person took part.
>
> **Coding errors do not make the result.** Correcting all the errors found (Section 5, item 5) makes the drop larger: 0.455 (95% interval 0.210 to 0.715) in place of 0.427.
>
> **The size depends on what is counted.** With only the first five names of each answer, 40 brands have a score in every round and the drop is 0.20 (0.05 to 0.34). The same 40 brands give 0.29 with every name counted, so more than half of the distance from 0.43 comes from the brands that fall out. The cut itself works in both directions. With five to eight names the drop is smaller than with every name on the same brands, and with three or four it is larger (Table S4). Four names give 0.33 (0.09 to 0.56) on 35 brands, which give 0.23 with every name. The drop stays above zero in all six cuts, and its size is not settled.
>
> **A change inside one generation.** GPT-4o mini, the stand-in, allows a change inside the older generation. Table 5 changes one older model at a time.
>
> Table: One change at a time to the older set, on the 50 brands with a score in every round of every set (post hoc). Pairs of the same round are left out, because the sets share answers there.
>
> | One change | Repeat | Across | Drop |
> |:---------------------------------------|---:|---:|:-----------------------------|
> | GPT-4o mini for GPT-4o | 0.73 | 0.61 | 0.12 (0.03 to 0.25) |
> | Anthropic's newest model | 0.77 | 0.64 | 0.12 (0.04 to 0.25) |
> | Google's newest model | 0.76 | 0.66 | 0.10 (0.02 to 0.20) |
> | OpenAI's newest model | 0.71 | 0.44 | 0.26 (0.09 to 0.47) |
> | All three newest models | 0.78 | 0.37 | 0.41 (0.18 to 0.67) |
>
> A smaller model of the same generation moves the order about as much as the newest model of Anthropic or Google does. OpenAI's newest model moves it more on the point estimate, and the distance from the change to GPT-4o mini may be chance (0.14, 95% interval −0.02 to 0.31). The age of the models is therefore not shown to be the reason.

**r2.40. Why:** asked for by the cold review: rewritten around what the design shows, and shorter.

*Before:*

> Which models answer is part of what the score measures. Earlier comparisons could not say so, because the settings, the number of answers and the dates had changed together with the models. Here they did not. A brand's place on Consistency belongs to the set of models that produced it, and two places taken from two sets are not two readings of one thing. 
>
> The loss shows on both measures. Which brands the models name evenly changed, and so did the brands on which they agree question by question.
>
> The ratio behind the score had lost order in earlier comparisons, and the confounds left the cause open. The loss appears again here with the settings matched, on more brands than the score covers. The settings alone cannot explain it. The answers of December 3, given with the earlier settings, also agree with the present ones about as well as these agree among themselves (Section 3.5).
>
> Other explanations stay open. The older models are near the end of their service, and vendors do not say whether such a model is served as before. The newest models reason before they answer and the older ones mostly do not, which is part of the change and was not separated. At Google the change is also one from a small model to a large one, and the drop remains without Google's models (Table 6). 
>
> For practice, a series of Consistency scores should start again when the models behind it are replaced, and a report should name its models and its date beside each score. A brand that rises or falls across such a change has not been shown to have changed itself. In plain words, the order by how often AI names a brand mostly carried over (0.82, against 0.97 asked again). The order by how evenly the models name it mostly did not (0.35 against 0.78). Readings of Consistency from before and after such a change should not be compared. How often a brand is named is the steadier number for tracking, and single brands still jumped (Section 3.7). A rate from before the change should not be set beside one from after it unless both sets of models were asked side by side.

*After:*

> Which models answer is part of what the score measures. With the settings sent, the number of answers and the dates held equal, the order of brands on Consistency agreed far less between the two sets of models than between two askings of one set. Agreement question by question and the ratio behind the score show the same loss. The settings alone cannot explain it.
>
> The result is about two sets of three models. It does not separate newer models from other models, since a change within the older generation moves the order too (Table 5). Other features changed as well. The newest models reason before they answer, Google's changed from a small model to a large one, and vendors do not say whether a model near its end is served as before.
>
> A fall in agreement does not mean that the standing of the brands changed. The score rests on which of the models name a brand, and nothing here shows that this pattern outlives a change of models (Section 3.2). How often a brand is named kept most of its order. Single brands still moved a great deal: Rhode went from 6% of the answers to 48%, and Anastasia Beverly Hills from 45% to 10%.
>
> For practice, a report should print the models and the date beside each score. Readings of Consistency from before and after a change of models should not be compared. Naming rates should be compared across a change only when both sets of models were asked side by side. A brand that moves at such a change has not been shown to have changed itself.

**r2.41. Why:** asked for by the cold review: fewer and clearer limits; the wider interval over questions is in Section 3.2.

*Before:*

> 1. **Six models.** The result describes one older and one newest model per vendor. Another three could behave in another way. Google's older model is from its small tier.
> 2. **Models near their end.** GPT-4o and Claude Opus 4.5 were weeks from retirement. Vendors do not say whether such a model is served as before.
> 3. **Defaults differ.** The settings sent were the same. The defaults that applied are not the same numbers at every vendor, or for every model of one vendor.
> 4. **Only often-named brands.** The primary test covers 51 of 112 brands. A brand without a score cannot lose one.
> 5. **Questions held fixed.** The verdicts treat the 30 questions as given. The interval that draws them again is wider.
> 6. **Shared data.** The correlations behind the drop share rounds and brands, so they hold less independent information than their number suggests.
> 7. **Days and months.** Four rounds within three hours measure the noise of asking again. They say nothing about change over months.
> 8. **No person read the answers.** Rules found the names on a list, and they erred. "MAC" alone was not counted, as the registration says, and this happened more in the older models' answers (60, all from Claude Opus 4.5) than in the newest (26). "L'Oréal" alone was missed in 15 and 9. Henry Ford was counted as Ford in seven answers of Gemini 4 Carbon, and "a patron of the arts" as Patrón in one of Gemini 2.5 Flash-Lite. Correcting all of it makes the drop larger (0.455, 95% interval 0.210 to 0.715, post hoc).
> 9. **One setting of use.** The questions are in US English, cover five consumer categories and went through an interface for developers. Assistants for consumers add search, memory and location.
> 10. **No link to buyers.** The study does not show that the score, its order or its change matters to sales.
> 11. **Outside sources.** Some outside studies are described from their abstracts, from summaries of their pages or from press reports. The literature search was short.

*After:*

> 1. **Six models.** There is one older and one newest model per vendor. The intervals draw brands, and one draws questions too. None draws models, so another three could behave in another way.
> 2. **Defaults.** The settings sent were the same. The defaults behind them may differ by vendor and by model.
> 3. **Often-named brands.** The primary test covers the 51 of 112 brands that both sets named often enough in every round. Another 21 had a score in every round with one set only, and the test leaves them out.
> 4. **Hours, and no months.** Four rounds within three hours measure the noise of asking again. They say nothing about change over months.
> 5. **No person read the answers.** Rules found the names, and they erred. "MAC" alone was not counted, as registered, in 60 answers of the older models and 26 of the newest, and "L'Oréal" alone in 15 and 9. Eight answers counted another use of the word as Ford or Patrón.
> 6. **One setting of use.** The questions are in US English, cover five consumer categories and went through an interface for developers. Assistants for consumers add search, memory and location.
> 7. **No link to buyers.** The study does not show that the score, its order or its change matters to sales.
> 8. **Outside sources.** Some are described from abstracts, summaries or press reports.

**r2.42. Why:** shorter; nothing that carries a result is lost (6: future research).

*Before:*

> The next step is to find what in the newer models moves the order. A comparison of neighboring versions from one vendor, or of one model with its reasoning turned down, would change one feature at a time. A score that can be carried from one set of models to the next needs a bridge. Both sets are asked the same questions in the same days, at every replacement, and the result is published whichever way it falls.

*After:*

> The next step is to change one feature at a time: a sibling model of the same age, a neighboring version, or one model with its reasoning turned down. A score that can be carried from one set of models to the next also needs a bridge, with both sets asked the same questions in the same days at every replacement.

**r2.43. Why:** the record of who did what is complete.

*Before:*

> A further session, which had written none of it, checked the result (Section 3.8).

*After:*

> A further session, which had written none of it, checked the result (Section 3.7). One more reviewed the text as a journal reviewer would, and another computed the reviewer's figures again and revised the text.

**r2.44. Why:** the two re-analyses left this paper, and both results stay visible here.

*Before:*

> This paper is written for `v68/paper/` in the same place.

*After:*

> This paper is written for `v68/paper/` in the same place. Two other registrations used the same answers for questions of their own: `v1.38-prereg-r1` (undetermined) and `v1.39-prereg-r1` (confirmed). Each has a note of its own, `papers/v1_38/v1_38_note.pdf` and `papers/v1_39/v1_39_note.pdf`. [To be checked when the notes are public.]

**r2.45. Why:** a gap or an unclear point found by the cold review (References to add (1)).

*Before:*

> Feinstein, A. R., & Cicchetti, D. V. (1990).

*After:*

> Dolnicar, S., & Rossiter, J. R. (2008). The low stability of brand-attribute associations is partly due to market research methodology. *International Journal of Research in Marketing, 25*(2), 104-108.
>
> Feinstein, A. R., & Cicchetti, D. V. (1990).

**r2.46. Why:** a gap or an unclear point found by the cold review (References to add (2)).

*Before:*

> González Castro, P. U. (2026a). *Five-Month

*After:*

> Gao, I., Liang, P., & Guestrin, C. (2025). Model equality testing: Which model is this API serving? *International Conference on Learning Representations (ICLR 2025)*.
>
> González Castro, P. U. (2026a). *Five-Month

**r2.47. Why:** two references for the text above, read on their own pages (abstract; for Kumar and Kumari also the section on the two versions).

*Before:*

> Malthouse, E., Lee, K.-Y.,

*After:*

> Kim, E. M., Garg, A., Peng, K., & Garg, N. (2025). Correlated errors in large language models. *Proceedings of the 42nd International Conference on Machine Learning, PMLR 267*, 30038-30066.
>
> Kumar, P., & Kumari, N. (2026). What does an AI visibility score measure? Separating the brand from the noise in GEO. *arXiv preprint* arXiv:2612.20318.
>
> Malthouse, E., Lee, K.-Y.,

**r2.48. Why:** a gap or an unclear point found by the cold review (References to add (4)).

*Before:*

> Steenkamp, J.-B. E. M., & Baumgartner, H. (1998). Assessing

*After:*

> Spearman, C. (1904). The proof and measurement of association between two things. *American Journal of Psychology, 15*(1), 72-101.
>
> Steenkamp, J.-B. E. M., & Baumgartner, H. (1998). Assessing

**r2.49. Why:** a reference for the text above, read on its own page.

*Before:*

> Żatuchin, D. (2026). Forecasting brand mentions in LLM answers: Frozen predictions evaluated from hours to weeks. *arXiv preprint* arXiv:2610.19608 (version 2).

*After:*

> Żatuchin, D. (2026a). Forecasting brand mentions in LLM answers: Frozen predictions evaluated from hours to weeks. *arXiv preprint* arXiv:2610.19608 (version 2).
>
> Żatuchin, D. (2026b). After the model change: Answer history predicts brand mentions in a new Gemini model better than brand memory. *arXiv preprint* arXiv:2612.08345.

## Draft r3 of the paper, December 24, 2026

Two reasons: the brands with a tie that were found after the result (December 23, 2026), and a second cold reading in which every figure was computed again. No registered label, number or rule changed. The new sentences of the Declarations wait for the author's yes.

**r3.1. Paper. Why:** the date of this draft.

*Before:*

> date: "23 December 2026"

*After:*

> date: "24 December 2026"

**r3.2. Paper. Why:** the date of this draft.

*Before:*

> DRAFT r2, 23 December 2026.

*After:*

> DRAFT r3, 24 December 2026.

**r3.3. Paper. Why:** three figures were given after a coding correction and the fourth before it, and none of the three stands in that form in the paper cited.

*Before:*

> When the older models gave way to the newest ones, the order agreed at 0.306 in one test (González Castro, 2026b) and 0.21 in another (González Castro, 2026e).

*After:*

> When the older models gave way to the newest ones, the order agreed at 0.306 in one test (González Castro, 2026b) and 0.21 in another (0.18 after a correction of the coding; González Castro, 2026e). The other three figures include that correction. The first reports printed 0.681, 0.687 and 0.310.

**r3.4. Paper. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> Table: The drop on the score without tied brands and without one vendor. Brackets hold 95% intervals. Only the first row carries a verdict.

*After:*

> Table: The drop on the score without tied brands and without one vendor. Brackets hold 95% intervals. Only the first row carries a verdict. "Post hoc" marks runs made after the result.

**r3.5. Paper. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> | Without six brands with an ownership or agency tie | 47 | 0.76 | 0.35 | 0.41 (0.18 to 0.66) |

*After:*

> | Without six brands with an ownership or agency tie, as registered | 47 | 0.76 | 0.35 | 0.41 (0.18 to 0.66) |
> | Without four more brands with an agency tie (post hoc) | 47 | 0.78 | 0.33 | 0.45 (0.20 to 0.72) |
> | Without all ten (post hoc) | 43 | 0.76 | 0.33 | 0.42 (0.18 to 0.68) |

**r3.6. Paper. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> | Without every brand with a declared tie | 32 | 0.78 | 0.36 | 0.42 (0.19 to 0.62) |

*After:*

> | Without every brand with a tie declared before the answers | 32 | 0.78 | 0.36 | 0.42 (0.19 to 0.62) |
> | Without every brand marked in the Appendix (post hoc) | 30 | 0.76 | 0.30 | 0.45 (0.20 to 0.65) |

**r3.7. Paper. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> Eight more parts are in the supplement (Table S2). In all 13 the interval reads as it does in the test, and the drop runs from 0.38 to 0.50. The three rows without a vendor and the one without every declared tie were declared before any answer existed.

*After:*

> Eight more parts are in the supplement (Table S2). In all 16 the interval reads as it does in the test, and the drop runs from 0.38 to 0.50. The three rows without a vendor and the one without every tie declared before the answers were themselves declared before any answer existed. The three post hoc rows follow ties with four brands that were found after the result (see the Declarations).

**r3.8. Paper. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> and an addition from the record of deviations, made before the lock, follows it.

*After:*

> and an addition from the record of deviations, made before the lock, follows it. A second addition, made after the result, stands last and is marked as such.

**r3.9. Paper. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> The list is not exhaustive, since supplier and agency relationships are not always public.
>
> ## Use before publication {-}

*After:*

> The list is not exhaustive, since supplier and agency relationships are not always public.
>
> **[Waiting for the author's yes.]** **Addition made after the result (December 23, 2026; to be filed as Entry 5 of `DEVIATIONS.md`).** Agencies in the network of Cheil Worldwide have worked for four more brands measured here. The text above does not mention Cetaphil and Sennheiser, and it names Volkswagen and L'Oréal Paris for other ties only.
>
> *Headphones.* McKinney, an agency of Cheil Worldwide, made a campaign for Sennheiser in September 2014, and Sennheiser was still named as its client in August 2015.
>
> *Skincare and makeup.* Barbarian, an agency of Cheil Worldwide, was named global digital agency of Cetaphil in November 2020. An agency directory lists Galderma, Cetaphil's owner, as a client of McKinney, also part of Cheil, since 2025. Cheil's office in India did shopper marketing for one hair color line of L'Oréal Paris in 2013.
>
> *Cars.* Cheil has worked for Volkswagen in China since a 2018 pitch and in the Middle East since about January 2020. An undated agency profile also names Hyundai. An agency directory lists Daimler as a client of Iris since 2018 and names no make.
>
> *Spirits.* Iris worked for Johnnie Walker by September 2014, before Cheil bought its first stake in the agency in November 2014. That brand has no mark.
>
> The four brands are marked in the table, and the registered run without tied brands still includes them. Without the four, computed after the result, the drop on the score is 0.45 (95% interval 0.20 to 0.72) over 47 brands. Without them and the six registered ones it is 0.42 (0.18 to 0.68) over 43. No label changes. These are agency relationships and none involves ownership. The ties come from public pages read by sessions of Claude, and no person has checked them. The list is not exhaustive, since agency work is not always public.
>
> ## Use before publication {-}

**r3.10. Paper. Why:** who did the work of this draft.

*Before:*

> and another computed the reviewer's figures again and revised the text.

*After:*

> and another computed the reviewer's figures again and revised the text. After that, separate sessions searched public pages for ties, and one more added them, computed the figures of this paper with code of its own and read it again as a critic.

**r3.11. Paper. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026); the signs now follow that table, where the double dagger covers ownership too.

*Before:*

> § Owned by a company in the corporate group of the author's employer. † An agency of that group has worked for the brand. ‡ A company of that group supplies the brand's maker, now or in the past, or had a joint company with its owner. The Declarations give the details.

*After:*

> † An agency in the corporate group of the author's employer has worked for the brand, now or in the past. ‡ The group owns the brand (Denon), supplies its maker, now or in the past, or had a joint company with its owner. The † of Sennheiser, Cetaphil, Volkswagen and L'Oréal Paris was added on December 23, 2026, after the result. The Declarations give the kind of work and the years.

**r3.12. Paper. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> Sennheiser & 100

*After:*

> Sennheiser\textdagger{} & 100

**r3.13. Paper. Why:** one sign for ownership and supply.

*Before:*

> Denon\S{} &

*After:*

> Denon\textdaggerdbl{} &

**r3.14. Paper. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> Cetaphil & 88

*After:*

> Cetaphil\textdagger{} & 88

**r3.15. Paper. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> L'Oréal Paris\textdaggerdbl{} &

*After:*

> L'Oréal Paris\textdagger{}\textdaggerdbl{} &

**r3.16. Paper. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> Volkswagen\textdaggerdbl{} &

*After:*

> Volkswagen\textdagger{}\textdaggerdbl{} &

**r3.17. Paper. Why:** the last row of the table stood alone on a page.

*Before:*

> \renewcommand{\arraystretch}{1.18}

*After:*

> \renewcommand{\arraystretch}{1.14}

**r3.18. Paper. Why:** the share is 87.5%, and other halves in the table are rounded up.

*Before:*

> Charlotte Tilbury & 87 (79 to 91) & 97 (96 to 98) & 87\% & 87\%

*After:*

> Charlotte Tilbury & 87 (79 to 91) & 97 (96 to 98) & 88\% & 87\%

**r3.19. Paper. Why:** the share is 37.5%, and other halves in the table are rounded up.

*Before:*

> Hennessy & 92 (87 to 96) & 87 (85 to 88) & 34\% & 37\%

*After:*

> Hennessy & 92 (87 to 96) & 87 (85 to 88) & 34\% & 38\%

**r3.20. Supplement. Why:** the date of this draft.

*Before:*

> DRAFT r2, 23 December 2026.

*After:*

> DRAFT r3, 24 December 2026.

**r3.21. Supplement. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> Only the first row carries a verdict.
>
> | Part of the data

*After:*

> Only the first row carries a verdict. "Post hoc" marks runs made after the result, without brands whose ties were found then (see the Declarations of the paper).
>
> | Part of the data

**r3.22. Supplement. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> | Without six brands with an ownership or agency tie | 47 | 0.76 | 0.35 | 0.41 (0.18 to 0.66) |

*After:*

> | Without six brands with an ownership or agency tie, as registered | 47 | 0.76 | 0.35 | 0.41 (0.18 to 0.66) |
> | Without four more brands with an agency tie (post hoc) | 47 | 0.78 | 0.33 | 0.45 (0.20 to 0.72) |
> | Without all ten (post hoc) | 43 | 0.76 | 0.33 | 0.42 (0.18 to 0.68) |

**r3.23. Supplement. Why:** a tie found after the result, from the program's table of ties (version 1.1, December 23, 2026).

*Before:*

> | Without every brand with a declared tie | 32 | 0.78 | 0.36 | 0.42 (0.19 to 0.62) |

*After:*

> | Without every brand with a tie declared before the answers | 32 | 0.78 | 0.36 | 0.42 (0.19 to 0.62) |
> | Without every brand marked in the Appendix (post hoc) | 30 | 0.76 | 0.30 | 0.45 (0.20 to 0.65) |

## Draft r4 of the paper, December 24, 2026

Two reasons: the author's own statement on conflicts of interest, and a last reading as a critic. No registered label, number or rule changed, and the registered texts stay word for word. The new figure comes from `posthoc_two_drops_v0_68.py`.

**1. v0_68_paper_draft.md. Why:** the number of this draft.

*Before:*

> DRAFT r3, 24 December 2026.

*After:*

> DRAFT r4, 24 December 2026.

**2. v0_68_paper_draft.md. Why:** the name of the program was never spelled out.

*Before:*

> This study concerns Consistency, one of the two scores of the AIAS program. It asks

*After:*

> This study concerns Consistency, one of the two scores of the AI Availability Score (AIAS) program. It asks

**3. v0_68_paper_draft.md. Why:** the statement had no source.

*Before:*

> OpenAI had announced the end of GPT-4o for January 14, 2027.

*After:*

> OpenAI had announced the end of GPT-4o for January 14, 2027 (OpenAI, 2026).

**4. v0_68_paper_draft.md. Why:** the text set the two drops side by side and did not say that the interval of their difference reaches zero.

*Before:*

> That is a drop of 0.16 (0.07 to 0.32), against 0.43 for the score on the same brands (post hoc).

*After:*

> That is a drop of 0.16 (0.07 to 0.32), against 0.43 for the score on the same brands (post hoc). The gap between the two drops is 0.27 (−0.01 to 0.53), so it may be chance.

**5. v0_68_paper_draft.md. Why:** the author's decision of December 24, 2026: his own short statement takes the place of the list of brands drafted for the Declarations, and the public record keeps the brands, the sources and the figures; and a reader could not see why 51 less 6 makes 47.

*Before:*

> The three post hoc rows follow ties with four brands that were found after the result (see the Declarations).

*After:*

> The three post hoc rows follow ties with four brands that were found after the result (`DEVIATIONS.md`, Entry 5). Four of the six brands of the second row are among the 51.

**6. v0_68_paper_draft.md. Why:** the paragraph was described as a text of the record, and it was a retelling of the table there.

*Before:*

> and an addition from the record of deviations, made before the lock, follows it.

*After:*

> and a summary of an entry in the record of deviations, made before the lock, follows it.

**7. v0_68_paper_draft.md. Why:** the author's decision of December 24, 2026: his own short statement takes the place of the list of brands drafted for the Declarations, and the public record keeps the brands, the sources and the figures. This list was drafted for the paper after the lock and is no registered text. The registered paragraphs above it stay word for word.

*Before:*

> **Addition made before the lock (`DEVIATIONS.md`, Entry 3).** A check of every conflict-of-interest statement in the program, finished on December 23, 2026, found ties that the first paragraph leaves out or describes wrongly. They come from public pages read that day. The check was made by a session of Claude, from Anthropic, which is itself one of the companies concerned.
>
> *Makers of the models.* Anthropic's announcement of its funding round of May 28, 2026 names Samsung as a strategic infrastructure partner. The Korean press reports that Samsung Electronics took the stake and gives no amount. Claude Opus 4.5 and Claude Fable 5.2 are measured here, and Claude was used to prepare the study. Samsung SDS, an associate company, resells Claude and ChatGPT Enterprise and is a Google Cloud partner. Alphabet, the owner of Google, is one of the five largest customers of Samsung Electronics.
>
> *Cars.* Harman International supplies sound systems to BMW, Cadillac, Ford, Polestar, Toyota and Volkswagen, and has supplied Mercedes-Benz. Samsung SDI has battery contracts with BMW (2021 to 2031), Hyundai (2023), Mercedes-Benz (April 2026) and Rivian (2021). It agreed in 2016 to supply Lucid (present state not found) and supplied the battery of one Bentley model. It shared a battery plant with General Motors, the owner of Chevrolet and Cadillac, until August 2026, and the two still develop a battery cell together. Samsung Electronics has a chip contract of \$16.5 billion with Tesla (July 2025 to December 2033) and makes car processors for Hyundai. The source phase also names Porsche. No car brand in the registry belongs to the group.
>
> *Skincare, makeup and spirits.* Hotel Shilla, a Samsung affiliate, held 30% of a company formed with L'Oréal from 2022 until January 2025. L'Oréal owns Lancôme, SkinCeuticals, La Roche-Posay, CeraVe, Maybelline, L'Oréal Paris and NYX, and makes Armani Beauty under license. Hotel Shilla's duty-free shops sell spirits.
>
> *Services of this kind.* Cheil Worldwide, a Samsung affiliate, sells AI-visibility services.
>
> *Correction.* The first paragraph calls Samsung SDI a subsidiary. Samsung Electronics held 19.4% of its ordinary shares on September 30, 2026, so it is an associate.
>
> *What this changes in the study.* No question, brand, model, setting, bar or rule changed. Two further readings of the primary drop were declared before any answer existed and are in Section 3.6: one without every brand named in these declarations, and one without each vendor in turn. The list is not exhaustive, since supplier and agency relationships are not always public.

*After:*

> **More ties, recorded before the lock.** `DEVIATIONS.md`, Entry 3, lists with their sources the ties that the text above leaves out or describes wrongly. They are supply contracts, now or in the past, with at least 13 of the 24 car brands, a joint company with the owner or maker of eight skincare and makeup brands, which ended in January 2025, and duty-free shops that sell spirits. Cheil Worldwide also sells AI-visibility services, the kind of measurement reported here. No question, brand, model, setting, bar or rule changed. Two further readings of the primary drop were declared in that entry before any answer existed, and they are in Section 3.6. The list is not exhaustive.

**8. v0_68_paper_draft.md. Why:** the author's decision of December 24, 2026: his own short statement takes the place of the list of brands drafted for the Declarations, and the public record keeps the brands, the sources and the figures.

*Before:*

> A second addition, made after the result, stands last and is marked as such.

*After:*

> The author's own statement, made after the result, stands last.

**9. v0_68_paper_draft.md. Why:** the author's decision of December 24, 2026: his own short statement takes the place of the list of brands drafted for the Declarations, and the public record keeps the brands, the sources and the figures.

*Before:*

> **[Waiting for the author's yes.]** **Addition made after the result (December 23, 2026; to be filed as Entry 5 of `DEVIATIONS.md`).** Agencies in the network of Cheil Worldwide have worked for four more brands measured here. The text above does not mention Cetaphil and Sennheiser, and it names Volkswagen and L'Oréal Paris for other ties only.
>
> *Headphones.* McKinney, an agency of Cheil Worldwide, made a campaign for Sennheiser in September 2014, and Sennheiser was still named as its client in August 2015.
>
> *Skincare and makeup.* Barbarian, an agency of Cheil Worldwide, was named global digital agency of Cetaphil in November 2020. An agency directory lists Galderma, Cetaphil's owner, as a client of McKinney, also part of Cheil, since 2025. Cheil's office in India did shopper marketing for one hair color line of L'Oréal Paris in 2013.
>
> *Cars.* Cheil has worked for Volkswagen in China since a 2018 pitch and in the Middle East since about January 2020. An undated agency profile also names Hyundai. An agency directory lists Daimler as a client of Iris since 2018 and names no make.
>
> *Spirits.* Iris worked for Johnnie Walker by September 2014, before Cheil bought its first stake in the agency in November 2014. That brand has no mark.
>
> The four brands are marked in the table, and the registered run without tied brands still includes them. Without the four, computed after the result, the drop on the score is 0.45 (95% interval 0.20 to 0.72) over 47 brands. Without them and the six registered ones it is 0.42 (0.18 to 0.68) over 43. No label changes. These are agency relationships and none involves ownership. The ties come from public pages read by sessions of Claude, and no person has checked them. The list is not exhaustive, since agency work is not always public.

*After:*

> **The author's statement (24 December 2026).** "I work for Samsung Electronics America, the US consumer electronics company. Other companies in the Samsung group, including its ad agencies, work with many brands, and some may be in this study. My employer had no role in this research."
>
> `DEVIATIONS.md`, Entry 5, made after the result, names four more brands with an agency tie. It gives the sources and the figures without them. No label changes.

**10. v0_68_paper_draft.md. Why:** the author's decision of December 24, 2026: his own short statement takes the place of the list of brands drafted for the Declarations, and the public record keeps the brands, the sources and the figures.

*Before:*

> was added on December 23, 2026, after the result. The Declarations give the kind of work and the years.

*After:*

> was added after the result. The Declarations and `DEVIATIONS.md` (Entries 3 and 5) give the details.

**11. v0_68_paper_draft.md. Why:** who did the work of this draft.

*Before:*

> computed the figures of this paper with code of its own and read it again as a critic.

*After:*

> computed the figures of this paper with code of its own and read it again as a critic. One more session put the author's statement in, checked the references against public records and read the paper again as a critic.

**12. v0_68_paper_draft.md. Why:** the statement on the end of GPT-4o had no source.

*Before:*

> Pilapil, L. (2026, October 16).

*After:*

> OpenAI. (2026). *Deprecations*. Read on December 24, 2026, at <https://platform.openai.com/docs/deprecations>
>
> Pilapil, L. (2026, October 16).

**13. v0_68_supplement_draft.md. Why:** the date was that of draft r2.

*Before:*

> date: "23 December 2026"

*After:*

> date: "24 December 2026"

**14. v0_68_supplement_draft.md. Why:** the number of this draft.

*Before:*

> DRAFT r3, 24 December 2026.

*After:*

> DRAFT r4, 24 December 2026.

**15. v0_68_supplement_draft.md. Why:** the author's decision of December 24, 2026: his own short statement takes the place of the list of brands drafted for the Declarations, and the public record keeps the brands, the sources and the figures.

*Before:*

> without brands whose ties were found then (see the Declarations of the paper).

*After:*

> without brands whose ties were found then (`DEVIATIONS.md`, Entry 5).

**16. v0_68_supplement_draft.md. Why:** the figure has fewer rows than the table.

*Before:*

> The dashed line marks 0.10. Only the first row is a test.

*After:*

> The dashed line marks 0.10. Only the first row is a test. The three post hoc rows of Table S2 are not drawn.
