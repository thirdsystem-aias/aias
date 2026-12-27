"""texts_v0_81.py -- the words of the v0.81 paper for every outcome its registration allows. Written on December 24, 2026, before v0.80 or DeepSeek
had been asked anything. fill_paper_v0_81.py picks the outcome from the scorer's file and fills in the {figures}. Nothing here is a result."""

US = ["claude-fable-5-2", "gpt-6-astra", "gemini-4-carbon"]
DS = "deepseek-flash"
AI = {US[0]: "Claude Fable 5.2", US[1]: "GPT-6 Astra", US[2]: "Gemini 4 Carbon", DS: "DeepSeek V4.1 Flash"}
SETS = {"grid": "the fixed grid", "claude": "Claude", "openai": "GPT", "google": "Gemini"}
CATEGORIES = {"skincare": "Skincare", "makeup": "Makeup", "shampoo": "Shampoo", "toothpaste": "Toothpaste", "mattresses": "Mattresses", "cookware": "Cookware", "luggage": "Luggage", "running": "Running shoes", "jeans": "Jeans",
              "jackets": "Outdoor jackets", "coffee": "Packaged coffee", "dogfood": "Dog food", "hotels": "Hotel chains", "airlines": "Airlines", "insurance": "Car insurance", "chocolate": "Chocolate"}

FIG = "The three US models are alike at {us} on average, and DeepSeek is alike to them at {ds}. The gap is {gap} (95% interval {low} to {high})"

A = {
    "further": FIG + ", and the hypothesis is confirmed. Every check registered beside the test agrees.",
    "further_turns": FIG + ", and the hypothesis is confirmed. The result turns on {turns}, so it cannot be quoted without that condition.",
    "not_further": FIG + ". The hypothesis is falsified: if DeepSeek is further away, it is by less than the margin.",
    "little": FIG + ". The whole interval lies below the margin, so the hypothesis is falsified. DeepSeek is the least alike of the four, but by little{ABS}.",
    "nearer": FIG + ". DeepSeek is nearer to the US models than they are to each other, and the hypothesis is falsified.",
    "open": FIG + ". The test is undetermined.",
    "noisy": FIG + ". The gap passes the margin, but DeepSeek gave only {same}% of the same names when it was asked twice. The test is undetermined.",
    "once": FIG + ". The rule also asks how steady DeepSeek is, and its second answers are missing. The test is undetermined.",
    "not_last": FIG + ". The gap passes the margin, but {last} is less like the other models than DeepSeek is. The test is undetermined.",
    "few": "Only {usable} of the 16 categories had enough answers, and the rule asks for 14. The test is therefore undetermined, and the figures are a description.",
}

R = {
    "further": "The hypothesis is confirmed. " + FIG + ". All four conditions hold. The interval is above zero and the mean gap reaches 0.05. DeepSeek has the lowest mean likeness to the three others ({ds}; the next lowest is {next}, {next_v}). Asked twice, it gave {same}% of the same names.",
    "further_turns": "The hypothesis is confirmed by the registered rule. " + FIG + ". All four conditions hold, and DeepSeek gave {same}% of the same names when it was asked twice. The result turns on {turns}. The registration asks that this be said wherever the result is stated.",
    "not_further": "The hypothesis is falsified. " + FIG + ". The interval lies below the margin of 0.05 and includes zero. The data fit no gap at all, and they fit a small one in either direction.",
    "little": "The hypothesis is falsified. " + FIG + ". The interval lies above zero and below the margin of 0.05, and the registration had fixed in advance that a gap of this size would not count. DeepSeek is the least alike of the four, but by little: its mean likeness to the three others is {o_ds}, and the next lowest is {next}, {next_v3}.{CHECKS}",
    "nearer": "The hypothesis is falsified. " + FIG + ". The whole interval lies below zero, so DeepSeek is nearer to the US models than they are to each other. A single US model that stands apart from the rest would produce this as well. The test asked only whether DeepSeek is further away.",
    "open": "The test is undetermined. " + FIG + ". {why}",
    "noisy": "The test is undetermined. " + FIG + ", which passes the first two conditions. {why} A model that answers mostly by chance looks different without having other favorites, and this study cannot separate the two.",
    "once": "The test is undetermined. " + FIG + ". The rule asks that DeepSeek give half of the same names when it is asked twice. Its second answers are missing, so this cannot be checked.",
    "not_last": "The test is undetermined. " + FIG + ", which passes the first two conditions. {why}",
    "few": "The test is undetermined, because the rule asks for 14 categories and only {usable} count. " + FIG + " over those. These figures are a description and carry no verdict.",
}

WHY = {
    "range": "The interval includes zero, so a gap of zero cannot be ruled out.",
    "small": "The mean gap is under the margin, and the interval reaches above it.",
    "noisy": "Asked twice, DeepSeek gave {same}% of the same names, and the rule asks for 50%.",
    "not_last": "The rule also asks that DeepSeek be the least like the others, and that is {last}.",
}

D = {
    "further": "DeepSeek's brands differ from those of three US models by more than the three differ among themselves. The size of the gap has to be kept in view: on average it shares {five_ds} of its five most named brands with a US model.",
    "further_turns": "By the registered rule DeepSeek's brands differ from those of three US models by more than the three differ among themselves. The checks weaken the result, because it does not hold when {turns_when}. It should be read as a first sign that another study has to repeat.",
    "not_further": "In these categories DeepSeek's brands are not further from those of the US models by the margin that was fixed. This is a statement about averages. A single brand or category can still differ, as Sections 3.1 and 3.4 show, and a mean gap smaller than 0.05 would not count under the rule.",
    "little": "DeepSeek is the least alike of the four models, but by little. The gap is {gap} ({low} to {high}), less than the difference that had been fixed as worth reporting. Even that small gap depends on the check, as Section 3.3 shows. Three of the four older or smaller US models in Section 2.6 had larger gaps, by rough figures.",
    "nearer": "DeepSeek's brands lie closer to those of the US models than those lie to each other. One reading is that DeepSeek names what the three have in common. Another is that one US model stands apart. Table 1 shows how far each model is from the rest.",
    "open": "The study cannot say whether DeepSeek's brands are further away. The interval gives the range of gaps that fit the data, and more categories would narrow it. In simulations a real gap of about 0.05 was confirmed in only a third of cases, so an open result was likely if the true gap is near the margin.",
    "noisy": "DeepSeek's lists differ from those of the US models, and they also differ from DeepSeek's own lists when it is asked again. A share taken from one answer of DeepSeek is therefore a poor guide to its next answer. Several answers to each question would be needed to compare its favorites with those of the others.",
    "once": "The study cannot say whether DeepSeek's brands are further away or only less steady, because DeepSeek was not asked a second time. The figures describe one answer to each question.",
    "not_last": "DeepSeek is apart from the US models, and it is not the model that stands furthest from the rest. The three US models are a mixed group here, and the comparison of DeepSeek with their average hides that.",
    "few": "The study cannot say whether DeepSeek's brands are further away, because too few categories can be compared. Which categories are missing, and which model gave no brand there, matters more than the averages.",
}

CHECKS = " The small gap does not hold in every check. In {n_zero} of the eight other runs of the test the interval includes zero, and so it does with {models} left out (Section 3.3)."
ABS_BEST = "in the best case for spelling ({best})"
ABS_LEFT = "with {model} left out ({left})"
LABELS = " For this result the label says only that the gap stays below 0.05. It does not say that there is a gap: the interval includes zero in {n_zero} of the eight."
LEFT = " With {model} left out, the gap is {gap} ({low} to {high})."
STEADY = "Asked twice, DeepSeek gave {same}% of the same names, and the rule asks for 50%. Three US models gave 90% in an earlier study with other questions, so the two shares are not a fair comparison."

LOOK = "The average says little about a single brand. A company whose buyers use DeepSeek can put its own questions to it, more than once, before it plans anything."
DO = {      # one practical step for a brand manager, by outcome
    "further": "For a brand manager one practical step follows. If buyers use DeepSeek, the brand has to be looked at there by itself, because a figure from a US model does not stand in for it.",
    **dict.fromkeys(("further_turns", "open", "noisy", "once", "not_last", "few"), "For a brand manager one practical step follows. No plan should rest on a difference, or on its absence, before a further study. " + LOOK),
    **dict.fromkeys(("not_further", "little", "nearer"), "For a brand manager one practical step follows. This result is no reason to set up separate work for DeepSeek. " + LOOK),
}

ONCE = "The US models answered once, so the condition on two answers is taken as met for them."
WHO = {
    "none": "Applied to each US model in DeepSeek's place, the same rule confirms none of them. " + ONCE,
    "us": "Applied to each US model in DeepSeek's place, the same rule confirms {model}: its gap to the other three is {gap} (95% interval {low} to {high}). It is the model that stands apart in this group. " + ONCE,
    "none_few": "The rule gives no verdict for any of the four, because too few categories count.",
}

TURNS = {"with_the_second_answers": "which of DeepSeek's two answers is used", "without_names_that_one_ai_alone_gives": "names that only one of the models gives", "best_case_for_spelling": "how brand names are spelled",
         "with v0.80's joins too": "how spellings are joined"}
TURNS_WHEN = {"with_the_second_answers": "DeepSeek's second answers are used", "without_names_that_one_ai_alone_gives": "names given by one model alone are left out", "best_case_for_spelling": "unlisted spellings get the benefit of the doubt",
              "with v0.80's joins too": "the joins of the ranking study are added"}

SPELLING = {
    "held": "Spelling is unlikely to be the reason for the gap. In the best case for spelling, where every unlisted name that DeepSeek alone gives counts for a known brand it seems to miss, the gap is still {gap} ({low} to {high}).",
    "fell": "Spelling alone could explain the gap. In the best case for spelling, where every unlisted name that DeepSeek alone gives counts for a known brand it seems to miss, the gap is {gap} ({low} to {high}) and the hypothesis is no longer confirmed.",
    "shown": "In the best case for spelling, a name outside the file that DeepSeek alone gives counts for a known brand it seems to miss, if there is one. There the gap is {gap} ({low} to {high}).",
}

NOT_RUN = """# v0.81: DeepSeek was not compared

**Date:** {{date}}

This study was registered on December 24, 2026 (tag `v0.81-prereg-r1`, OSF `ec6wh`, folder `v81`). It asked whether DeepSeek names brands further from those of three US models than the three are from one another.

{why}

There is no result. This says nothing about DeepSeek's brands in either direction. A later attempt needs a new registration.
"""
WHY_NOT_RUN = {
    "ranking": "It was to use the answers of the ranking study (v0.80), and those were not collected in their window. By the registration, DeepSeek was then not asked either, and nothing was spent.",
    "model": "The ranking study (v0.80) lost one of its three US models. The rule needs three, so there is no test.",
    "served": "DeepSeek's service answered under another name than the registered model. The program stopped at that call.",
    "window": "The calls were not complete when the window closed on December 31, 2026 (US Central), and too few questions were answered for the rule to be applied.",
    "answers": "Fewer than two categories had 43 questions that all four models answered with a brand, so nothing could be compared.",
}
