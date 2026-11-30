"""
Text of the cross-cultural identity-load brief (TS-BR-v0.65-r1, DRAFT). Managerial register: plain findings, no
hypothesis labels. Every number is a {KEY} placeholder filled by reports/build_brief_v0_65.py from
brief_v0_65_values.py (unknown key -> KeyError). Note markers are {N1}, {N2}, ... (small_print.NoteSeq, per page).
Forked from reports/brief_v0_62_content.py (branch brief-v0-62).
"""

TITLE = "In Spanish, Korean and Chinese, AI models tied the same brands to culture as in English"
KICKER = "BRIEF · CROSS-CULTURAL IDENTITY LOAD"
RUNNING_LABEL = "AIAS™ v0.65 · November 2026"

STANDFIRST = ("AI models name some brands mostly when asked what is popular, what celebrities use or what is "
              "iconic, and less when asked which brand is best. Asked the same questions in Spanish, Korean and "
              "Chinese, three models gave the same brands that cultural lead as in English{N1}. Brands that lean "
              "on it in English kept less of their visibility in the other languages{N2}. Korean fell one brand "
              "short of the minimum the plan set{N3}.")

NUMBERS = [
    {"value": "{H1_ES}", "unit": "", "label": "Agreement with the English pattern, Spanish",
     "source": "95% interval {H1_ES_LO} to {H1_ES_HI}; {H1_CONF} needed"},
    {"value": "{H1_KO}", "unit": "", "label": "Agreement with the English pattern, Korean",
     "source": "{H1_KO_N} brands, under the {FLOOR} required: no verdict"},
    {"value": "{H1_ZH}", "unit": "", "label": "Agreement with the English pattern, Chinese",
     "source": "95% interval {H1_ZH_LO} to {H1_ZH_HI}"},
]

NOTES_P1 = [
    "Agreement: the within-category rank correlation (centred) between each brand's cultural lead in English (the "
    "v0.42 wave, same models, no web search) and in the language asked. Cultural lead: the share of cultural "
    "questions whose answer names the brand minus the share of category questions that do. Brands named in some "
    "but not all answers in both languages: {H1_ES_N} in Spanish, {H1_KO_N} in Korean, {H1_ZH_N} in Chinese, of "
    "{N_TRIO} in skincare, cosmetics and cars. The plan counts {H1_CONF} or above (p under {ALPHA}, at least "
    "{FLOOR} brands) as holding and under {H1_FALS} as not holding; p {H1_ES_P} in each language.",
    "Partial rank correlation of the English cultural lead with visibility in the language, holding English "
    "visibility fixed ({H2_ES_N} brands): {H2_ES} in Spanish, {H2_KO} in Korean, {H2_ZH} in Chinese. The plan "
    "counts {H2_CONF} or below (p under {ALPHA}) as holding; only Chinese reaches it.",
    "Without the four brands with a disclosed tie to the author's employer, Chinese also falls under the minimum "
    "({COI_ZH_N} brands; agreement {COI_ZH}).",
]

# ---------------------------------------------------------------- page 2
KICKER_P2 = "WHAT WE FOUND AND WHAT IT MEANS"

SECTIONS = [
    ("What we found", [
        "<b>The cultural lead carried across languages.</b> Agreement with the English pattern was {H1_ES} in "
        "Spanish, {H1_KO} in Korean and {H1_ZH} in Chinese, far above the {H1_CONF} the plan set before any of "
        "these answers existed. The plan confirms Spanish and Chinese. Korean, with {H1_KO_N} brands, fell one short "
        "of the {FLOOR} it required and has no verdict. English agreed with its own earlier reading, on another "
        "panel of models, at {D3}.",
        "<b>Culture-led brands kept less of their visibility.</b> Given how often English answers named them, "
        "brands with a larger cultural lead in English were named less often in the other languages: {H2_ES} in "
        "Spanish, {H2_KO} in Korean and {H2_ZH} in Chinese. The direction held in every language; the strength met "
        "the plan only in Chinese.",
        "<b>The balance between the two kinds of question held.</b> On average the cultural lead moved by {H3_ES} "
        "in Spanish, {H3_KO} in Korean and {H3_ZH} in Chinese, on a scale from −1 to +1; Spanish stays inside the "
        "plan's no-change band of {EPS}. Both kinds of question named the brands more often in Spanish and less "
        "often in Korean and Chinese.",
    ]),
    ("How firm it is", [
        "Without the four brands with a disclosed tie to the author's employer ({COI_UNITS} brands left), Chinese "
        "falls under the minimum, and the visibility result fails in Spanish ({COI_H2_ES}) and holds in Korean "
        "({COI_H2_KO}). Kept to the questions whose translations were coded equivalent, agreement stays between "
        "{DRIFT_MIN} and {DRIFT_MAX}, but each language falls under the minimum ({DRIFT_ES_N}, {DRIFT_KO_N} and "
        "{DRIFT_ZH_N} brands). Checks on off-language answers, script and brand-name aliases could not be run from "
        "the locked code.",
    ]),
    ("What it means for brands that sell in several languages", [
        "If a brand's AI visibility in English rests on cultural questions, it rests on them in these three "
        "languages too, for the same models and for questions that name no market. Such a brand may also keep less "
        "of its visibility outside English; that result is firm in Chinese only. Measure the level in each "
        "language.",
    ]),
    ("How the result was reached", [
        "No model was called and nothing was paid. The study re-read the answers that the non-English wave (v0.62) "
        "collected on November 25, 2026 from Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon, without web "
        "search, three runs each, to six questions in each of skincare, cosmetics and cars ({N_TRIO} brands), "
        "against the same questions in English. The plan was locked on November 13, before those answers existed, "
        "and the study was scored once on November 30. The translations were made and checked by AI models only.",
    ]),
]

NOTES_P2 = [
    "Data: the Spanish, Korean and Chinese answers of v0.62 beside the English answers of the v0.42 wave, same "
    "models and settings; no country or market is named in any question, so the study compares languages; it "
    "does not compare national cultures. Correlations are centred within-category Spearman correlations with 95% bootstrap "
    "intervals.",
    "Pre-registered at tag v0.65-prereg-r1, deposited on OSF before the answers it re-reads were collected: "
    "osf.io/ec6wh, folder v65. Paper: Does Identity Load Travel Across Languages? (AIAS™ v0.65, draft).",
]

SOURCE_LINE = ("Every number in this brief is read by code from the study's verdict file "
               "(osf/v65/outputs/v65_verdicts.json) and the locked scorer's constants; none is typed.")

DISCLOSURES = {
    "conflicts_of_interest": (
        "The author is employed by a consumer-electronics company; it and its affiliates are named in the paper's "
        "Declarations. In cars, group subsidiaries supply components (tier 2/3) to several registry brands. A "
        "marketing company of the group (Cheil Worldwide) or its agency Iris has worked for Chevrolet, BMW, "
        "Bentley and Eucerin, which are among the brands studied, and for Jack Daniel's, used only in an "
        "exploratory analysis with the headphones registry, which includes a group brand (Denon); further supply "
        "contracts and duty-free retail are listed in the paper. Korean is the group's home-market language; "
        "only registry brands are coded. These brands stay in every analysis as locked, and every result is also "
        "reported without the four studied ones."),
    "held_out_brands": ("No brand was held out or added: the study used the {N_TRIO} brand units of three "
                        "registries fixed in earlier studies."),
    "ai_use": "{AI_USE}",
    "independence": ("Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third "
                     "System does not accept compensation contingent on improving a brand's AI Availability Score."),
}
