"""
Text of the Coverage wording brief (TS-BR-v1.26-r1). Managerial register: plain findings, no hypothesis labels.
Every number is a {KEY} placeholder filled by reports/build_brief_v1_26.py from brief_v1_26_values.py (unknown key
-> KeyError). Note markers are {N1}, {N2}, ... (small_print.NoteSeq, numbered per page). DRAFT, not published.
"""

TITLE = "Coverage holds when people ask for the best brands and breaks when they ask for five"
KICKER = "BRIEF · COVERAGE PAPER B, NEW COLLECTION"
RUNNING_LABEL = "AIAS™ Methodology v1.26 · December 2026"

STANDFIRST = ("We asked AI models the same {CEPS} buying situations three ways. Asking which brands are best kept the "
              "Coverage order about as well as asking the original question again{N1}. Asking for exactly five brands "
              "didn't{N2}, so the study's planned test failed. OpenAI's newest model{N3} gave the same split.")

NUMBERS = [
    {"value": "{RT_RHO}", "unit": "", "label": "Brand order agreement, original question asked again",
     "source": "Rank correlation; {RT_N} brands, three weeks apart"},
    {"value": "{W2_RHO}", "unit": "", "label": "Brand order agreement, asked for the best brands",
     "source": "Same session; {W2_N} brands; needed {LINE_CONF}"},
    {"value": "{W1_RHO}", "unit": "", "label": "Brand order agreement, asked for five brands",
     "source": "Fails at {LINE_FALS} or below; {W1_N} brands"},
]

NOTES_P1 = [
    "Within-category rank correlation of the Coverage score between Coverage Paper A's answers and the same question "
    "asked again about three weeks later ({RT_RHO}, {RT_N} brands), and between that question and the \"best\" wording "
    "in the same session ({W2_RHO}, {W2_N} brands). The plan counted a wording as stable if its correlation was no more "
    "than {GAP_CONF} below the repeat and significant.",
    "With \"Name five brands\" the correlation was {W1_RHO} ({W1_N} brands; p = {W1_P}), {D_W1} below the repeat; the "
    "plan's failure line was {GAP_FALS} below it. Those answers named {LL_W1_MEAN} of the studied brands per "
    "situation against {LL_W0_MEAN}, so fewer brands could be scored.",
    "With GPT-6.2 Astra in place of GPT-6 Astra: {NF1_RHO} for five brands, which fails, and {NF2_RHO} for \"best\", "
    "which passes.",
]

# ---------------------------------------------------------------- page 2
KICKER_P2 = "WHAT WE FOUND AND WHAT IT MEANS"

SECTIONS = [
    ("What we found", [
        "<b>Asking again moves the order a little.</b> The original question, asked again three weeks after Coverage "
        "Paper A, ordered brands with a correlation of {RT_RHO}. That's the yardstick: a new wording passes if it moves "
        "the order about as little.",
        "<b>The \"best\" wording kept the order.</b> Asking which brands are best for each situation gave {W2_RHO}, "
        "level with the repeat, and the agreement was positive in every category.",
        "<b>Asking for five brands broke it.</b> The correlation fell to {W1_RHO}, and it was negative in "
        "{CAT_W1_NEG} of five categories. Capped lists named {LL_W1_MEAN} of the studied brands per answer against "
        "{LL_W0_MEAN}, which left {RATED_N3_W1} brands with enough mentions to score, against {RATED_N3_W0}. Under "
        "capped lists the score also moved closer to how often a brand is named.",
        "<b>The newest model agrees.</b> With OpenAI's newest flagship in the panel, five brands failed again "
        "({NF1_RHO}) and \"best\" held ({NF2_RHO}).",
    ]),
    ("How firm it is", [
        "These checks sit beside the result and don't replace it. At a lower scoring threshold more brands are scored "
        "and the five-brand result is marginal; at a higher one too few brands are left to decide anything. Reading "
        "curly apostrophes in brand names as plain ones, a check added after the main scoring, makes the newest-model "
        "\"best\" result marginal ({QNF2_RHO}); the study's result doesn't change.",
    ]),
    ("What it means for a marketer", [
        "A brand's Coverage reading depends on whether the question lets the AI name as many brands as it wants. Keep "
        "questions open when you track Coverage, and don't compare readings taken with capped lists against open ones. "
        "Asking for the best brands is fine, and it's close to how many buyers phrase the question.",
    ]),
    ("How the result was reached", [
        "The plan was registered and locked before any new answer existed. Four models answered all {ANSWERED} "
        "questions in one session for {SPEND}, and the answers were scored once. The test that failed is reported "
        "as it came out.",
    ]),
    ("What comes next", [
        "We recommend that Coverage questions keep the open form. Other wordings, such as a market cue or a question in the second "
        "person, need their own registered studies.",
    ]),
]

NOTES_P2 = [
    "Data: {CEPS} buying situations in five categories (headphones, skincare, cosmetics, cars, spirits), each asked "
    "three ways, {RUNS} runs, to Claude Fable 5.2, GPT-6 Astra, Gemini 4 Argon and GPT-6.2 Astra with search off; "
    "{ANSWERED} of {EXPECTED} answers. The Coverage score is Paper A's; a brand is scored when the models name it "
    "often enough. Correlations are Spearman rank correlations within category.",
    "Pre-registered at tag v1.26-prereg-r1 and deposited on OSF before the first call: osf.io/ec6wh, folder "
    "methodology/v1_26. The paper (Does the Question's Wording Move the Brand Order? AIAS™ Methodology v1.26), data "
    "and code are to be deposited in the same folder.",
]

SOURCE_LINE = ("Every number in this brief is read by code from the study's output files "
               "(osf/methodology/v1_26/outputs/v126_verdicts.json and its companions); none is typed.")

DISCLOSURES = {
    "conflicts_of_interest": (
        "The author is employed by a consumer-electronics company; it and its affiliates are named in the paper's "
        "Declarations. The headphones registry includes Denon, which has belonged to the employer's group since "
        "September 23, 2025 (through Harman International); it had replaced AKG, another group brand, before that "
        "study's lock, and its group ownership was noticed only on November 10, 2026. In cars, group subsidiaries "
        "supply components (tier 2/3) to several registry brands, and further supply contracts with Tesla and "
        "Hyundai are listed in the paper. A marketing company of the group (Cheil Worldwide) or its agency Iris has "
        "worked for Chevrolet, BMW, Bentley, Jack Daniel's and Eucerin. These five brands and Denon stay in every "
        "analysis; every main test was also run without them, which changed no result. The situation questions name "
        "no brand, and brands outside the registries aren't counted."),
    "held_out_brands": ("No brand was held out or added: the study asked about the {UNITS} brands of five "
                        "registries fixed in earlier studies."),
    "ai_use": "{AI_USE}",
    "independence": ("Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third "
                     "System does not accept compensation contingent on improving a brand's AI Availability Score."),
}
