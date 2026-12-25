# DEVIATIONS: v0.85 (does your line work on AI?)

Dated entries, oldest first. The registration is `prereg/PRE_REGISTRATION_v0_85.md`.

## Entry 0: conflict of interest (December 25, 2026, before the lock)

The statement of the registration's §8 is the whole of it. No brand of the author's employer or of the group it belongs to is among the brands used. No search for agency or supply ties was made, and none is claimed.

## Entry 1: separate review (December 25, 2026, before the lock)

Done by another session of the same AI model that drafted the study. No model was asked anything. What it did and changed:

1. **Blind scorer.** Written from the registration's text and the layout of the files in `prereg/`, and frozen before any script was opened (SHA-256 `538ea8ccd0426b40b412ccc229ba496322ef42f6032278217284899820205154`). On made-up answers it agreed with the study's scorer on the main label and figure. Seven differences: whether the leader of a category can be a brand outside the list, how places inside a category are scaled, whether "&" cuts a name such as H&M, which full stops cut (not the one in "Carl's Jr."), and whether fame weighs the models the same when answers are missing (five unclear sentences, now clear; for fame the study's scorer was changed); one error in the study's scorer, which gave equal lifts different places when their sums differed in the last digits (now rounded); and one error of the blind scorer itself with a web address in a table. `checks/blind_scorer_v0_85.py` is the version after that.
2. **The ideas.** Read against a rule written down first: an idea names no kind of product, customer, place or company fact that the line doesn't name. 27 of the 158 ideas were reworded, because they leaned on what the brand sells (beef for Wendy's "Always Fresh. Never Frozen.", coffee for Starbucks, treats for Dairy Queen), or pointed to a campaign or a model name. Two lines went out, Arby's and Chrysler's, because nothing is left to ask for. The mark of Auntie Anne's line changed to "can't be checked". The reviewer had seen the brands beside the ideas, so this wasn't a blind reading.
3. **The main test.** An AI that only knows what each brand sells or is known for passes it. The registration now says so in its summary, in §5, and in a fixed sentence after CONFIRMED. The words for FALSIFIED said "hardly more often", which would be wrong for a real gain of six points; they now give the bar. The figure without cars and fast food is printed.
4. **Files.** The public tables listed the lines in the order of people's scores, though without the scores. They're now in the order of the alphabet. Two descriptions of characters weren't on the pages given as their source; both were changed.
5. **An interval.** The error of the partial rank correlation used n - g - 2 and now uses n - g - 3, the usual one.

## Entry 2 (after the lock and before the first call, December 25, 2026): the texts for every ending

**What.** The paper, the report for brand managers and the site entry were written for every ending of the registration's §6: CONFIRMED, FALSIFIED, UNDETERMINED and too few answers, with all three readings beside them. Programs take the figures from `v85_verdicts.json` and `v85_coded.csv` and choose the sentences by fixed conditions. When this was written, at 08:47 US Central on December 25, 2026, the study's data folder held one file, the check that the models are served, and no file of answers.

**The fixed sentences** of §6 are read from the registration by program and appear word for word.

**What the texts add to the registration.** None of it changes a rule, a figure or a label.

1. *A link the other way.* The rule for "little or no link" asks only that the interval ends under 0.30. An interval wholly below zero gets that label too, although better known lines would then lead less. Made-up answers showed it. The label and its sentence stay, and the texts then add that the interval is below zero.
2. *A loss.* If the whole interval of the main figure is below zero, the texts say so beside FALSIFIED.
3. *Four descriptions that the registration doesn't list by name:* on how many ideas the owner is named most, how many lines have a lift of zero or less, how many lines known in 90% of answers have a lift under ten points, and the brand named most on each idea. The last one is needed for §6, which promises that the figures by line show who is recommended; the scorer's table has only the leader.
4. *Too few answers.* The scorer's file still holds figures. The texts name the model and the reason and interpret none of them.
5. *Conflicts of interest.* The registration says that some brands "may be in this study". The texts say that some are, because v0.75's registration, public before this lock, lists ties with brands of this study. The paper also names the ties with the makers of the models, which the registration gives by reference to v0.80.
6. *After a yes.* All texts say that a gain may only mean that an AI knows what the brand sells. The report tells managers not to use it to defend a line or its budget.

**People's scores.** No program of the texts opens the survey's table, and a test holds it. The two rank correlations with the scores are printed, as registered. No score of a line is.

**Tests.** 504 made-up result files (seven forms of the main result, each side reading, with and without every warning) and 14 sets of made-up answers read by the study's own reader and scorer. In every one the fixed sentences that belong are there and no others. The people's scores in them are made up as well.

**SHA-256 of the files**

```
1052a73acd8c7c2d8a243bd7a8032702abefda849265d50d7359616574fa8579  papers/v0_85/values_v0_85.py
7c63344220d275b454d267db4356aefbc4b3e6f0db9a8728df5496bf19e35672  papers/v0_85/texts_v0_85.py
530b00d57a12e833b91300350d0c94a705ac5eb726b7038854e7459011cdd986  papers/v0_85/v0_85_paper_template.md
0f8848eec5b9d58d3a5e92cfdedb33e8771686388ba9ffdc33a2ec74a036926a  papers/v0_85/fill_paper_v0_85.py
e2df0382ddc2bb554abd1d5573deb4f4949178afb9d95f3ada5db41aded8471f  papers/v0_85/tables_as_tabular.lua
ea30746ade2b5ff8501e056548795f4ebc6c524ae4c3105768333cb881f6774a  reports/brief_v0_85_content.py
4061a309e34b4e6d0483f96bd1c23445d4994276001d3b7b968dbb399918a9f4  reports/build_brief_v0_85.py
b8e6ba744a65e87cf197a056755d08316b7d42bb288027e222f0d70ba5d8770b  scripts/site_v0_85.py
26ff40eafb02346771c8e9d0edfd71409937f860daa0f164870881b5ebe0b925  scripts/build_charts_v0_85.py
9020c3d1f8a174206520bfe83029ddf96639c9f0189590412bea075a1a70734d  scripts/build_paper_v0_85.py
122c30449703dafdc1dee1b1b17a8566dfba1779bf2ab330cd6fa5e34c000c8c  papers/v0_85/made_up_v0_85.py
c03bff70cb1dab36fcf79b6724a9ec25bfc0551e3e31ff1e23d1a67fc06e978c  papers/v0_85/test_texts_v0_85.py
```

**If a text changes after this.** The change gets its own entry, with the reason. Corrections of figures, layout and grammar are allowed. No sentence on what the result means is made stronger.

**Effect on the question, the lines, the ideas, the questions, the rules and the scorers:** none.

**Public before the first call.** The files stay with the author until the paper is published.
