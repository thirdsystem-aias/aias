"""
Text of the AI choice brief (TS-BR-v0.46-r2; r1 reworded to the programme's voice rule on Pablo's go of Sun Nov 29, 2026, 9:00 am). Managerial register: plain findings, no hypothesis labels.
Every number is a {KEY} placeholder filled by reports/build_brief_v0_46.py from brief_v0_46_values.py (unknown key
-> KeyError); every sentence restates the Stage 2 report r1 final (v0.46, #76). Note markers are {N1}, {N2}, ...
"""

TITLE = "Asked to pick one brand for a buyer, AI models chose the brands they name most"
KICKER = "BRIEF · FROM NAMED TO CHOSEN"
RUNNING_LABEL = "AIAS™ v0.46 · November 2026"

STANDFIRST = ("Buyers have begun to ask AI assistants to pick a brand for them. Handed that decision for a "
              "hypothetical buyer and given the full list of a category, the three newest flagship models chose brands "
              "with high AI Presence, the ones they name prominently when asked about the category{N1}. The link "
              "held in every model and without any one category{N2}. The outcome is a stated choice, and nothing was "
              "bought{N3}.")

NUMBERS = [
    {"value": "{H1_U}", "unit": "", "label": "Chance a chosen brand outranks a random listed brand on Presence",
     "source": "90% interval {H1_LO} to {H1_HI}; {BAR} needed"},
    {"value": "{H2_U}", "unit": "", "label": "The same for free choices, with no list shown",
     "source": "{OPEN_OTHER} named a brand off the list"},
    {"value": "{CONC_CARS}", "unit": "", "label": "Distinct cars chosen from a list of {UNITS_CARS}",
     "source": "Skincare {CONC_SKIN}; cosmetics {CONC_COSM}"},
]

NOTES_P1 = [
    "Presence: how prominently a model names a brand when asked about its category, measured in the same collection "
    "with the programme's questions. The figure is a choice-weighted rank measure: {H1_U} is the chance that the "
    "chosen brand has higher Presence than a randomly drawn other brand of the same list ("
    "a value near one half would mean no link); permutation p {H1_P}. The plan counted {BAR} or above (with p under {ALPHA}) as the "
    "link holding and under {FALS} as not holding.",
    "Each model alone: {H1_MODEL_MIN} to {H1_MODEL_MAX}; leaving out any one of the four categories, {H1_LOCO_MIN} "
    "or above; without the brands with a disclosed tie to the author's employer, {H1_COI}.",
    "The models answered neutral buyer briefs (no preference; value for money; best quality); no store, price, "
    "rating or stock was shown, and web search and tools were off.",
]

# ---------------------------------------------------------------- page 2
KICKER_P2 = "WHAT WE FOUND AND WHAT IT MEANS"

SECTIONS = [
    ("What we found", [
        "<b>Choosing from the full list, the models picked brands with high Presence</b> "
        "({H1_U} against the {BAR} the plan set before any answer was collected), in every model ({H1_MODEL_MIN} to "
        "{H1_MODEL_MAX}). Choosing freely, without a list, they did the same ({H2_U}), and {OPEN_OTHER} of free "
        "choices named a brand outside the measured list.",
        "<b>Choices piled up on a few brands:</b> from the list, the three models together chose only {CONC_CARS} "
        "distinct cars and {CONC_SKIN} skincare brands, and every model chose Toyota in each of its {TOYOTA_N} car choices under "
        "the no-preference brief and again under the value brief. All three models' most frequent picks coincided in "
        "{AGREE_LIST} of category and brief cells. Asked for the best quality, they moved down from the most-named "
        "brands ({BRIEF_Q}, against {BRIEF_N} with no preference).",
        "<b>Where a brand sits in the models' lists also predicted the pick</b> "
        "({H3_U}), and next to Presence it multiplied the odds of being picked by {H4_OR} per standard deviation. "
        "But it fell short of the plan's test in every single model and in three of the four runs that leave out "
        "one category, so it counts as weak evidence.",
        "<b>List order mattered a little, too:</b> the chosen brand sat slightly earlier in the list than chance "
        "would put it ({H5_D} against {H5_NULL}, where the first position counts as zero and the last as one); the first position itself wasn't "
        "favoured ({H5_POS1} of picks, lists of {H5_MEANL} brands on average). The Presence result holds with the "
        "first and last positions left out ({H1_POSA}).",
    ]),
    ("What it means for brands", [
        "For these models, the single pick follows the prominence that Presence records: a brand the models rarely "
        "name is unlikely to be the brand they pick when a buyer hands them the decision. Most of the link runs "
        "through recall, whether a model calls the brand to mind; in {RK_SAME_N} of the four categories the models' "
        "recognition of the brands didn't vary. The choices back up Presence with behavioural evidence and add no "
        "new part to the AIAS score, and they say nothing about purchases, which other studies test.",
    ]),
    ("How the result was reached", [
        "Claude Fable 5.2, GPT-6.2 Astra and Gemini 4 Carbon, each its provider's newest generally available "
        "flagship by a rule fixed before the data, answered the Presence questions and three buyer briefs for the "
        "{LIVE} brands on sale in skincare, cosmetics, cars and premium spirits, with no list or with the full list "
        "in balanced orders: {CALLS_OK} of {CALLS} calls answered on November 28, 2026, for a paid total of {PAID}.",
    ]),
]

NOTES_P2 = [
    "Data: one collection after the plan was locked; the measured brands are those of four registries fixed in "
    "earlier studies. Intervals are 90% bootstrap intervals. Statistics added after scoring, none of them a verdict, "
    "are in DEVIATIONS Entry 10.",
    "Pre-registered at tag v0.46-stage1-ipa (locked November 27, 2026) and deposited on OSF before the first call. "
    "Report, data and code: osf.io/ec6wh, folders v46-stage1-lock and v46-stage2 (From Named to Chosen, AIAS™ v0.46).",
]

SOURCE_LINE = ("Every number in this brief is read by code from the Stage 2 report's numbers ledger "
               "(osf/v46/stage2/stage2_numbers_v0_46.json), filled from the single scoring run's files, and from the "
               "locked scorer's constants; none is typed.")

DISCLOSURES = {
    "conflicts_of_interest": (
        "The author is employed by a consumer-electronics company; it and its affiliates are named in the report's "
        "Declarations. The headphones category was not used, because the employer's group sells headphones. In "
        "cars, group subsidiaries supply components (tier 2/3) to several registry brands, and supply ties of the "
        "same kind with Tesla and Hyundai were found since. A marketing company of the group (Cheil Worldwide) or "
        "its agency Iris has worked for Chevrolet, BMW, Bentley, Jack Daniel's and Eucerin. These brands stay in "
        "every analysis as locked, and every result is also reported without them. No free choice named a brand "
        "of the employer's group."),
    "held_out_brands": ("No brand was added: the study used the {LIVE} brands on sale of four registries fixed in "
                        "earlier studies; car brands no longer sold were not listed."),
    "ai_use": "{AI_USE}",
    "independence": ("Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third "
                     "System does not accept compensation contingent on improving a brand's AI Availability Score."),
}
