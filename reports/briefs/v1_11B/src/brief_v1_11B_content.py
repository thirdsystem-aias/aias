"""
Text of the Sentiment Paper B brief (TS-BR-v1.11B-r1). Managerial register: plain findings, no hypothesis labels.
Every number is a {KEY} placeholder filled by reports/build_brief_v1_11B.py from brief_v1_11B_values.py (unknown key
-> KeyError). Note markers are {N1}, {N2}, ... (small_print.NoteSeq, numbered per page).
"""

TITLE = "Does AI read a brand’s tone the way people do?"
LINE = "People didn’t agree with each other enough to tell, so the AI’s reading stays unchecked."
KICKER = "BRIEF · SENTIMENT PAPER B"
RUNNING_LABEL = "AIAS™ v1.11 Sentiment Paper B · December 2026"

STANDFIRST = ("<b>" + LINE + "</b> {N_LABELLERS} people rated the tone of {N_UNITS} AI answers about brands, each answer twice{N1}. "
              "They agreed with each other too little to serve as a benchmark{N2}, so the study cannot confirm the "
              "AI judge. The judge sat closer to each person than people sat to each other{N3}.")

NUMBERS = [
    {"value": "{A_HH}", "unit": "", "label": "Agreement between two people",
     "source": "Krippendorff's alpha; {GATE} needed"},
    {"value": "{A_JH}", "unit": "", "label": "Agreement, AI judge and one person",
     "source": "{PAIRS} pairs of ratings"},
    {"value": "{A_STU}", "unit": "", "label": "Agreement between two students",
     "source": "Two Prolific raters: {A_PRO}"},
]

NOTES_P1 = [
    "{N_STUDENTS} branding graduate students and {N_PROLIFIC} paid raters on Prolific; {N_LABELS} ratings on the AI "
    "judge's own five-point scale and rules. One late student packet was excluded under the plan.",
    "Ordinal agreement on the {N_HH} answers rated by two people: {A_HH} (95% interval {A_HH_LO} to {A_HH_HI}). The "
    "plan required {GATE} before the judge could be compared with people.",
    "AI judge (Claude Opus 5.5) against one person: {A_JH} ({A_JH_LO} to {A_JH_HI}); {DELTA} above the agreement "
    "between two people on the same answers ({DELTA_LO} to {DELTA_HI}).",
]

KICKER_P2 = "WHAT WE FOUND AND WHAT IT MEANS"

SECTIONS = [
    ("What we found", [
        "<b>People did not agree well enough.</b> Two people rating the same answer agreed at {A_HH}, against the "
        "{GATE} the plan set for a usable benchmark. Under the plan, the study's verdict is inconclusive, and the "
        "AI Sentiment reading stays provisional.",
        "<b>The judge was closer to each person than people were to each other.</b> It agreed with one person at "
        "{A_JH}, {DELTA} above the agreement between two people. Its average rating differed from the people's by "
        "{B} points on a 0 to 100 scale (interval {B_LO} to {B_HI}; within ±{BIAS} counts as no bias).",
        "<b>Who rates matters.</b> Two branding students agreed at {A_STU}; two paid online raters at {A_PRO}, no "
        "better than chance. The judge agreed with students at {A_JSTU} and with online raters at {A_JPRO}. Four of the ten online "
        "raters were close to random. Removing the two caught by checks that do not use the judge, after the "
        "fact, lifts agreement between two people only to {A_HH_POST}: still far short of {GATE}.",
        "<b>Almost everything was mildly positive.</b> Most AI answers describe brands favourably, so nearly every "
        "rating fell between neutral and strongly favourable. Fine distinctions at that end of the scale are hard "
        "to make the same way twice.",
    ]),
    ("What it means for a marketer", [
        "An AI reading of how answers describe your brand is not yet checked against people, so treat it as a "
        "signal, not a score. The study does not show the judge is wrong: it shows that this panel of people was "
        "too inconsistent to show it is right. Who reads matters: people who know brands agree far more than paid "
        "online raters do.",
    ]),
    ("How the result was reached", [
        "The plan, fixed before any rating existed, sent each answer to two people and compared the judge with "
        "them only if the people first agreed with each other. Raters saw exactly what the judge saw and the "
        "judge's own written rules, and never saw its ratings. Nobody withdrew. An exploratory second part found "
        "that people's sense of how much a brand says about its buyer tracks the AI measure of identity "
        "({RHO}, {RHO_N} brands).",
    ]),
    ("What comes next", [
        "A second validation with trained raters, or more raters per answer, and a sample with more negative and "
        "mixed answers. Sentiment is not part of the AIAS™ score: Paper A kept it out because it overlaps with "
        "Presence.",
    ]),
]

NOTES_P2 = [
    "Data: {N_UNITS} passages of archived AI answers that name a brand, from 13 categories; the AI judge's ratings "
    "come from the locked v1.11 run. Agreement is Krippendorff's alpha (ordinal); intervals are 95% bootstrap "
    "intervals over answers. Identity: Spearman rank correlation, exploratory, permutation p {RHO_P}.",
    "Pre-registered at tags v1.11-paperB-prereg-r1 and r2, both deposited on OSF before any rating existed. Paper, "
    "ratings and code: osf.io/ec6wh, folder methodology/v1_11/paperB (Do People Agree with an AI Sentiment Judge?).",
]

SOURCE_LINE = ("Every number in this brief is read by code from the study's output files "
               "(results_primary_final_with_type_ci.json and results_part2_final.json); none is typed.")

DISCLOSURES = {
    "conflicts_of_interest": (
        "The author is employed by a consumer-electronics company; it and its affiliates are named in the paper's "
        "Declarations. No rated answer has a brand of the employer's group as its target brand; three answers "
        "about other headphone brands mention one in passing, and every result is unchanged without them. In "
        "cars, group subsidiaries supply components (tier 2/3) to several registry brands; these stay in every "
        "analysis as locked."),
    "held_out_brands": ("No brand was held out or added: the study rated answers about the brands of registries "
                        "fixed in earlier studies."),
    "ai_use": ("The author used Anthropic's Claude to assist with analysis code, drafting and editing of text, and "
               "figure production. The study design, pre-registered hypotheses and decision rules, and all "
               "interpretations are the author's; the author reviewed all content and takes full responsibility "
               "for it."),
    "independence": ("Self-funded; online raters were paid by the author, students were not paid. No brand was "
                     "contacted, sponsored the work or saw it before publication. Third System does not accept "
                     "compensation contingent on improving a brand's AI Availability Score."),
}
