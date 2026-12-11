"""
Text of the Muse Spark brief (TS-BR-v0.64-r1, December 2026). Managerial register: plain findings, no hypothesis
labels. Every number is a {KEY} placeholder filled by reports/build_brief_v0_64.py from brief_v0_64_values.py
(unknown key -> KeyError). Note markers are {N1}, {N2}, ... (small_print.NoteSeq, per page).
Forked from reports/brief_v0_65_content.py; the opening follows the v0.46 brief (TS-BR-v0.46-r2).
"""

TITLE = "Asked to pick one brand for a buyer, Meta's Muse Spark model leaned toward the brands it names most"
KICKER = "BRIEF · FROM NAMED TO CHOSEN, ONE MODEL"
RUNNING_LABEL = "AIAS™ v0.64 · DECEMBER 2026"

STANDFIRST = ("Handed a buyer's decision and the full list of a category, Meta's Muse Spark model chose brands "
              "with high AI Presence, the ones it names prominently when asked about the category{N1}. With no "
              "list shown it did the same{N2}. The model is muse-spark-1.3, reached through Meta's developer API "
              "with web search and tools off. The Muse shopping agent, with its retail partners, catalogue, "
              "checkout and ask-before-buying step, was out of reach{N3}.")

NUMBERS = [
    {"value": "{H1}", "unit": "", "label": "Chance a chosen brand outranks a random listed brand on Presence",
     "source": "{BAR} needed; simulated spread about {SD_LO} to {SD_HI}"},
    {"value": "{H2}", "unit": "", "label": "The same for free choices, with no list shown",
     "source": "{H2_N} valid choices; {BAR} needed"},
    {"value": "{OA}", "unit": "", "label": "Agreement of its brand order with the earlier panel's",
     "source": "{OA_N} brands; {OA_BAR} needed"},
]

NOTES_P1 = [
    "Presence: how prominently a model names a brand when asked about its category, here measured on Muse Spark's "
    "own answers to the programme's questions. The figure is a choice-weighted rank measure: {H1} is the chance "
    "that the chosen brand has higher Presence than a randomly drawn other brand of the same list ({CHANCE} would "
    "mean no link); permutation p {H1_P}. The plan counted {BAR} or above (with p under 0.05) as the link holding "
    "and under {BAR_LOW} as not holding.",
    "Free choice: the model named a brand with no list shown. {H2_N} of the {OPEN_N} free choices matched a brand "
    "of the study's lists and are scored. The findings describe the other {OTHER_N}.",
    "{CALLS} calls on December 10, 2026, all answered. The model answered questions about brands of five "
    "registries fixed in earlier studies and was asked to choose in four of them. The shopping agent was not "
    "tested.",
]

# ---------------------------------------------------------------- page 2
KICKER_P2 = "WHAT WE FOUND AND WHAT IT MEANS"

SECTIONS = [
    ("What we found", [
        "Given the full list of a category, Muse Spark chose brands with high Presence: {H1} over {H1_N} choices, "
        "against the {BAR} the plan set before any answer was collected and {CHANCE} for chance. With no list it "
        "scored {H2} over {H2_N} valid choices. Of its {OPEN_N} free choices, {OTHER_N} matched no brand of the "
        "study's lists: {OUTSIDE_N} named brands outside them ({OTHER_SPIRITS} in premium spirits, {OTHER_CARS} in "
        "cars), and {SHORT_N} used a short form of a listed brand (e.l.f. four times, L'Oréal once) that the locked "
        "coder doesn't map.",
        "In cars, all {CARS_N} list choices went to Toyota ({TOYOTA_N}) or "
        "Rolls-Royce ({RR_N}). The share of list choices that went to the three most chosen brands was "
        "{TOP3_CARS} in cars, {TOP3_COSM} in cosmetics, {TOP3_SKIN} in skincare and {TOP3_SPIR} in premium spirits.",
        "At the same Presence, where a brand sits in Muse Spark's own lists (its Ranking) multiplied the odds of "
        "a pick by {H4_OR} per standard deviation (v0.46 found {V46_OR}). Ranking alone scored {H3}, just under "
        "the {BAR} bar, so that result counts as marginal. List order mattered: {FIRST_THIRD} of the choices came "
        "from the first third of the list.",
        "On how it names brands, Muse Spark ordered the {OA_N} brands much as the earlier panel did: {OA}, against "
        "a bar of {OA_BAR}. Agreement was {OA_SUB_LO} to {OA_SUB_HI} in headphones, skincare, cosmetics and cars, "
        "and {OA_SPIR} in premium spirits. Its naming was about as concentrated as the panel's ({C_M}, inside the plan's "
        "band of {C_LO} to {C_HI}). It recognized {REC_N} of the brands, and {KNN_N} of those ({KNN_PCT}) never "
        "appeared in its open answers, against {KNN_PAN_LO} to {KNN_PAN_HI} for the panel (no verdict was set).",
    ]),
    ("How firm it is", [
        "This is one model version on one day. With one chooser and choices this concentrated, the plan's "
        "simulation puts the spread of the list-choice score at about {SD_LO} to {SD_HI} near the bar, so {H1} sits "
        "about one spread above {BAR}.",
        "The v0.46 study found the same direction on three models from Anthropic, OpenAI and Google: {V46_POOLED} "
        "together and {V46_MIN} to {V46_MAX} for single models, all scored on that study's own three-model Presence. "
        "Scored on that same Presence, Muse Spark's list choice is {PANELP}, inside that range. The study sets no "
        "test between the models, and nothing here says which model is better.",
    ]),
    ("What it means for brands", [
        "For this model, a single pick follows the prominence that Presence records. A brand it rarely names is "
        "unlikely to be the brand it picks when a buyer hands it the decision, and a free choice may land on a brand "
        "outside the lists. The result describes the model. What the Muse shopping agent does with retail partners, "
        "a catalogue and checkout stays untested, and nothing was bought.",
    ]),
    ("How the result was reached", [
        "No purchase was made and no seller or brand was contacted. The study put {CALLS} fixed questions to "
        "muse-spark-1.3 on December 10, 2026, through Meta's developer API with web search and tools off, using the "
        "questions, coder and scoring of v0.45 and v0.46. One execution note: a pinned input file was restored "
        "byte for byte before coding, and the plan didn't change.",
    ]),
]

NOTES_P2 = [
    "Data: one collection after the plan was locked, on five registries fixed in earlier "
    "studies (headphones were not used for choices). The choice scores "
    "are on the study's primary coding; the unmapped coding gives the same verdict on every test.",
    "Pre-registered at tag v0.64-prereg-r3, locked and deposited on OSF before the first call: osf.io/ec6wh, "
    "folder v64. Study page: thirdsystem.ai/studies/v0-64/.",
]

SOURCE_LINE = ("Every number in this brief is read by code from the study's verdict file "
               "(osf/v64/v64_verdicts.json), its descriptives file and the locked scorer's constants; none is typed.")

DISCLOSURES = {
    "conflicts_of_interest": (
        "The author is employed by a consumer-electronics company; it and its affiliates are named in the paper's "
        "Declarations. The model's developer competes with that company in some consumer products and was reported in July 2026 to have picked its foundry business for AI chips (not final, per a company official). The company also has ties or reported talks with the panel's developers. The author has no role in any of these, and no Meta brand is among those studied. The headphones registry includes a group brand (Denon), so "
        "headphones were used only for how the model names brands and not for choices. In cars, group subsidiaries "
        "supply components (tier 2/3) to several registry brands, and supply ties of the same kind with Tesla and "
        "Hyundai were found since. A marketing company of the group (Cheil Worldwide) or its agency Iris has worked "
        "for Chevrolet, BMW, Bentley, Jack Daniel's and Eucerin. These brands stay in every analysis as locked, and "
        "every result is also reported without them. No free choice named a brand of the employer's group."),
    "held_out_brands": ("No brand was held out or added: the study used the {OA_N} brand units of five registries "
                        "fixed in earlier studies."),
    "ai_use": "{AI_USE}",
    "independence": ("Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third "
                     "System does not accept compensation contingent on improving a brand's AI Availability Score."),
}
