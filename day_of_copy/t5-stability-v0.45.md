# Day-of copy: the t5 stability paper (v0.45)

Written Mon 2026-11-30 (runner, BOOST 2 item e), before t5's first call (Thu 2026-12-03 06:00 UTC). Nothing here is a result: every value is a placeholder in braces, filled on the day from `osf/v45/v45_verdicts.json` (written once by `score_v0_45.py --run`) and `comparison_SQ.json`. Copy lines start with `>`; each passed `voice_check.py` with 0 HARD (see `voice_check_output.txt`).

## Contents

1. Sources and outcome classes
2. Selection key (outcome to blocks)
3. Placeholders
4. Class CONFIRMED: brands kept their order over three weeks
5. Class PARTIAL: they partly kept it
6. Class FALSIFIED: the order didn't hold
7. Class UNDETERMINED: the test couldn't run
8. Sentences for the secondary tests and the six parts (every class)
9. Keeps-up copy, page by page
10. Open calls for Pablo

## 1. Sources and outcome classes

- **Pre-registration:** `osf/v45/prereg/PRE_REGISTRATION_v0_45.md` at tag `v0.45-prereg-r1` (`f827d9d`, branch `v0.45`). It has no wording table, so the outcome class here is the PRIMARY test's verdict, `H_Stab_Presence` (§2.2): CONFIRMED (ρ ≥ 0.70 and p < 0.05), PARTIAL (between, including 0.70 or more without significance), FALSIFIED (ρ < 0.50), UNDETERMINED (fewer than two N3 models kept in S0 at both waves). Verdict labels: §2.1.
- **Secondary tests** (sentences that travel with every class): `H_Stab_Consistency` (§2.3; UNDETERMINED below 40 brands or with a model dropped), `H_Stab_Drift` (§2.4; CONFIRMED means no drift beyond run-to-run noise), `H_Stab_Search_Presence` (§2.5). **The six parts** (§2.6): Ranking carried from v1.14 Stage 2 (`H3_Retest_Reliability`), the Grounding leg (active, since v1.13's gate is MARGINAL), Coverage and Sentiment NOT MEASURED. Reduced panel label: §2.1.
- **DEVIATIONS** (`osf/v45/anchor/DEVIATIONS.md`): Entry 1, the successor recognition judge (Claude Sonnet 5.5, J1 PASS); Entry 2, the pre-specified apostrophe sensitivity S-Q, with "coding-sensitive" for any test whose label differs.
- **Reporting rule:** §5.5 (every test, failures and undetermined ones included; parts not measured listed as such).

There is no rehearsal runbook for v0.45 (branch `rehearsal-t5` carries the lock and J1 commits only).

## 2. Selection key

| H_Stab_Presence | Blocks |
|---|---|
| CONFIRMED | T5-C-sum, T5-C-lead, then one line each from 8.1 to 8.6, keeps-up T5-K-*-C |
| PARTIAL | T5-P-sum, T5-P-lead, 8.1 to 8.6, keeps-up T5-K-*-P |
| FALSIFIED | T5-F-sum, T5-F-lead, 8.1 to 8.6, keeps-up T5-K-*-F |
| UNDETERMINED | T5-U-sum, T5-U-lead, 8.4 to 8.6 only, keeps-up T5-K-*-U |

Drift PARTIAL splits on its exact p, as the paper and the brief now do (`rehearsal-t5` f69fa1c): p_exact < .05 is PARTIAL_MOVED and takes T5-D-PARTIAL-MOVED; p_exact ≥ .05 is PARTIAL_OPEN and takes T5-D-PARTIAL-OPEN. With Presence CONFIRMED, PARTIAL_OPEN is the brief's HOLD_MOVED_OPEN class (title "…kept their brand order, with some movement not ruled out"): use T5-C-sum-OPEN in place of T5-C-sum. The site's draft "found" line follows the same key (`wire_site_t5.py`, `text_class`).

Add T5-RP (reduced panel) to every block when the common panel in S0 has two models. Add T5-SQ-diff when any label changes under S-Q, else T5-SQ-same. The lead's last sentence is the drift line from 8.1 for that word.

## 3. Placeholders

`{rho}` H_Stab_Presence ρ_pw; `{ci}` its 95% interval; `{rho_c}`, `{n_c}` H_Stab_Consistency; `{sr}` H_Stab_Drift's SR; `{rho_s}` H_Stab_Search_Presence; `{rho_r}`, `{n_r}` v1.14's retest; `{rho_g}`, `{n_g}` the Grounding leg; `{dropped_model}` the model left out; `{sq_tests}` tests whose label changes under S-Q; `{title}` the paper's title; `{month}` month of publication.

## 4. Class CONFIRMED

**T5-C-sum**

> Three weeks later, on the same three newest AI models, brands kept their order by how often they were named ({rho}, 112 brands).

**T5-C-sum-OPEN** (drift PARTIAL with p_exact ≥ .05)

> Three weeks later, on the same three newest AI models, brands kept their order by how often they were named ({rho}, 112 brands), with some movement not ruled out.

**T5-C-lead**

> We asked the newest model of each of three providers the same 142 questions about 112 brands in five categories a second time, three weeks after the first, with the same code and settings, and compared the two rounds with tests fixed before either existed. Brands kept their order by how often the models named them ({rho}, 112 brands; confirmed, as set in advance). {drift_line}

## 5. Class PARTIAL

**T5-P-sum**

> Three weeks later, on the same newest AI models, brands only partly kept their order by how often they were named ({rho}, 112 brands).

**T5-P-lead**

> We asked the newest model of each of three providers the same 142 questions about 112 brands in five categories a second time, three weeks after the first, with the same code and settings, and compared the two rounds with tests fixed before either existed. The order of brands by how often the models named them held only partly ({rho}, 112 brands), between the two bars we had set. {drift_line}

## 6. Class FALSIFIED

**T5-F-sum**

> Three weeks later, on the same newest AI models, the order of brands by how often they were named didn’t hold ({rho}, 112 brands).

**T5-F-lead**

> We asked the newest model of each of three providers the same 142 questions about 112 brands in five categories a second time, three weeks after the first, with the same code and settings, and compared the two rounds with tests fixed before either existed. The order of brands by how often the models named them didn’t hold ({rho}, 112 brands), below the lower of the two bars we had set. {drift_line}

## 7. Class UNDETERMINED

**T5-U-sum**

> Whether brands kept their order over three weeks on the newest AI models couldn’t be tested: too few of the models answered in both rounds.

**T5-U-lead**

> We set out to ask the newest model of each of three providers the same 142 questions about 112 brands a second time, three weeks after the first. Fewer than two of the three models answered enough of their questions in both rounds, so under the rule we fixed in advance the stability tests couldn’t run. The paper reports what was collected and why, and it makes no claim about stability.

## 8. Sentences for the secondary tests and the six parts

### 8.1 Drift beyond run-to-run noise (`H_Stab_Drift`; the `{drift_line}` of the leads)

**T5-D-CONFIRMED**

> The order moved no more between the two rounds than between two runs of the same round, so we found no drift beyond run-to-run noise.

**T5-D-PARTIAL-MOVED** (p_exact < .05)

> Between the two rounds the order moved a little more than between two runs of the same round ({sr}), short of a change a reader would notice.

**T5-D-PARTIAL-OPEN** (p_exact ≥ .05)

> The exact test found no movement between the two rounds beyond run-to-run noise ({sr}), but the order agreed less closely than the bar we set for no drift, so movement beyond run-to-run noise is not ruled out.

**T5-D-FALSIFIED**

> Between the two rounds the order moved more than run-to-run noise explains ({sr}), so something changed in three weeks on the same model names.

**T5-D-UNDETERMINED**

> Whether the order drifted beyond run-to-run noise couldn’t be judged, because {drift_cause}.

### 8.2 Consistency (`H_Stab_Consistency`)

**T5-Cons-CONFIRMED**

> How evenly the models named each brand also kept its order ({rho_c}, {n_c} brands).

**T5-Cons-PARTIAL**

> How evenly the models named each brand kept its order only partly ({rho_c}, {n_c} brands).

**T5-Cons-FALSIFIED**

> How evenly the models named each brand didn’t keep its order ({rho_c}, {n_c} brands).

**T5-Cons-UNDETERMINED**

> Whether Consistency kept its order couldn’t be determined, because {cons_cause}.

### 8.3 With web search on (`H_Stab_Search_Presence`)

**T5-S-CONFIRMED**

> With web search on, the order held as well ({rho_s}), so the models and their search results together stayed steady over three weeks.

**T5-S-PARTIAL**

> With web search on, the order held only partly ({rho_s}), and those answers carry that week’s web as well as the models.

**T5-S-FALSIFIED**

> With web search on, the order didn’t hold ({rho_s}), and since those answers depend on what the web showed that week, this reads the models and the web together.

**T5-S-UNDETERMINED**

> With web search on, too few models answered in both rounds to test the order.

### 8.4 Ranking, carried from v1.14 (`H3_Retest_Reliability`; reported here, owned there)

**T5-R-CONFIRMED**

> Where a brand sits among the brands named with it kept its order too ({rho_r}, {n_r} brands; from the Ranking study, v1.14), and Ranking stays reported as part of Presence.

**T5-R-other**

> Where a brand sits among the brands named with it came out {r_word} on the same retest ({rho_r}, {n_r} brands; from the Ranking study, v1.14), and Ranking stays reported as part of Presence.

### 8.5 Grounding's leg (active: v1.13's gate is MARGINAL)

**T5-G-CONFIRMED**

> With search on, brands kept their order on how often the answers rested on their own website ({rho_g}, {n_g} brands).

**T5-G-PARTIAL**

> With search on, brands partly kept their order on how often the answers rested on their own website ({rho_g}, {n_g} brands).

**T5-G-FALSIFIED**

> With search on, brands didn’t keep their order on how often the answers rested on their own website ({rho_g}, {n_g} brands).

**T5-G-UNDETERMINED**

> Too few brands had enough search-on answers in both rounds to test Grounding’s order ({n_g} brands, below the 30 we set).

### 8.6 Parts not measured, the panel, and the coding check

**T5-NM-Cov**

> Coverage wasn’t measured in this round, because its questions didn’t fit the budget.

**T5-NM-Sent** (when no locked Sentiment score exists at both rounds at scoring time; open call 6)

> Sentiment had no score on these models in both rounds when this paper was scored, so it’s listed as not measured.

**T5-RP** (only with a reduced panel)

> {dropped_model} answered too few of its questions in one round, so the tests use the other two models and carry the label reduced panel.

**T5-SQ-same**

> Reading the typographic apostrophe in two brand names, a check we set in advance, changes no verdict.

**T5-SQ-diff**

> Reading the typographic apostrophe in two brand names, a check we set in advance, changes {sq_tests}, so we report those as sensitive to coding.

**T5-J**

> A newer AI judge read the spirits recognition answers in both rounds, after it agreed with the retired one on every one of the earlier answers it was checked on.

## 9. Keeps-up copy, page by page

The paper releases no part. It changes the pages that say how far answers move over time.

**Home, common questions: "How often do the answers change?"** (insert after "... (0.310 across 73 brands, AIAS v0.42, November 2026).")

T5-K-FAQ-C:

> Three weeks later, on the same newest models, brands kept that order ({rho}, 112 brands, AIAS v0.45, {month}).

T5-K-FAQ-P:

> Three weeks later, on the same newest models, brands kept that order only partly ({rho}, 112 brands, AIAS v0.45, {month}).

T5-K-FAQ-F:

> Three weeks later, on the same newest models, that order didn’t hold ({rho}, 112 brands, AIAS v0.45, {month}), which is why we re-measure.

T5-K-FAQ-U: no change.

**Methodology, "Where the score stands today"** (one sentence after the v0.42 sentence)

T5-K-Meth-C:

> Three weeks later, on the same newest models (v0.45, {month}), brands kept their order by how often they were named ({rho}, 112 brands), {cons_clause}.

T5-K-Meth-P:

> Three weeks later, on the same newest models (v0.45, {month}), brands kept their order by how often they were named only partly ({rho}, 112 brands), {cons_clause}.

T5-K-Meth-F:

> Three weeks later, on the same newest models (v0.45, {month}), brands’ order by how often they were named didn’t hold ({rho}, 112 brands), {cons_clause}.

T5-K-Meth-U: no change.

`{cons_clause}` by `H_Stab_Consistency`: CONFIRMED "and their Consistency order held too ({rho_c}, {n_c} brands)"; PARTIAL "and their Consistency order held only partly ({rho_c}, {n_c} brands)"; FALSIFIED "and their Consistency order didn't hold ({rho_c}, {n_c} brands)"; UNDETERMINED "and whether their Consistency order held couldn't be determined".

**Methodology, "Not shown yet"**: no change.

**The idea**, **tools**, **About**: no change in any class. None of them reports how answers move over time.

**Featured study** (if Pablo features it)

T5-K-Feat-C:

> We asked the newest AI models the same questions three weeks apart, and brands kept their order by how often they were named.

T5-K-Feat-P:

> We asked the newest AI models the same questions three weeks apart, and brands only partly kept their order by how often they were named.

T5-K-Feat-F:

> We asked the newest AI models the same questions three weeks apart, and the order of brands by how often they were named didn’t hold.

## 10. Open calls for Pablo (each with a default)

1. **What sets the class.** v0.45 has no wording table, so the class here is the PRIMARY test's word. Default: as written; the drift result travels in every lead.
2. **Where the Home line goes.** Default: the common question "How often do the answers change?", after the v0.42 sentence.
3. **Featured study.** Default: the paper isn't featured; the AIAS releases of December are the stronger candidates.
4. **Whether the J1 line (T5-J) is public.** Default: in the paper and the study page, never on Home.
5. **"found" and "short" come from the published abstract** (CLAUDE.md step 7). Default: these lines are candidates, checked against the abstract on the day.
6. **Sentiment's leg.** v1.21 §8 says that if its gate passes, its t4 and t5 values are the locked Sentiment score v0.45 §2.6 waits for; its judge run starts Mon 12/7, after t5. Default: if those files exist when v0.45 is scored, the leg runs as §2.6 states and its line is written like 8.5 with "how favourably the answers described them"; otherwise T5-NM-Sent.
