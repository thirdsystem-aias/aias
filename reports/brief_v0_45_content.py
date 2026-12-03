"""
Text of the t5 stability brief (TS-BR-v0.45-r1; Tier 3, 2 pages, format of TS-BR-v0.46-r2). Managerial register:
plain findings, no hypothesis labels, no verdict words. Written BEFORE the data, one variant per pre-registered
outcome; reports/build_brief_v0_45.py picks the variant from the verdicts (the same cases as the paper's fill) and
fills every {KEY} from the scorer's outputs (unknown key -> KeyError). Note markers are {N1}, {N2}, ...
Every sentence here is a draft for Pablo's voice pass (book-voice-guide v1.4) on the day.
"""

KICKER = "BRIEF · THREE WEEKS LATER"
RUNNING_LABEL = "AIAS™ v0.45 · {MONTH}"

# ---------------------------------------------------------------- titles by headline class
TITLES = {
    "HOLD": "Three weeks on, AI models under the same names kept their brand order",
    "HOLD_MOVED": "Three weeks on, AI models kept their brand order, though it moved more than chance",
    "HOLD_MOVED_OPEN": "Three weeks on, AI models kept their brand order, with some movement not ruled out",
    "HOLD_NODRIFT": "Three weeks on, AI models kept their brand order",
    "PARTIAL": "Three weeks on, AI models kept part of their brand order",
    "BROKE": "Three weeks on, the same AI models ordered the same brands differently",
    "UNDET": "A three-week retest of AI brand Presence that the data couldn't settle",
}

STANDFIRST_OPEN = ("A score you track is only useful if it holds still when nothing about the brands has changed, "
                   "so I asked three AI models the same {QUESTIONS} questions about {BRANDS} brands that I'd asked "
                   "them three weeks earlier{N1}. ")
STANDFIRST = {
    "HOLD": STANDFIRST_OPEN + ("They named the brands in much the same order, and the two measurements differed about as "
                               "much as two runs of the same week do{N2}."),
    "HOLD_MOVED": STANDFIRST_OPEN + ("They named the brands in much the same order, though the order moved a bit "
                                     "more than two runs of the same week do{N2}."),
    "HOLD_MOVED_OPEN": STANDFIRST_OPEN + ("They named the brands in much the same order. The two measurements "
                                          "differed a little more than two runs of the same week do, too little to "
                                          "call it a change and too much to rule one out{N2}."),
    "HOLD_NODRIFT": STANDFIRST_OPEN + ("They named the brands in much the same order; whether the order moved "
                                       "more than two runs of the same week do couldn't be told this time{N2}."),
    "PARTIAL": STANDFIRST_OPEN + ("The second order stayed related to the first but agreed with it less closely "
                                  "than the plan required for a stable score{N2}."),
    "BROKE": STANDFIRST_OPEN + ("The order the models gave the brands changed more than the plan allowed, under the "
                                "same model names{N2}."),
    "UNDET": STANDFIRST_OPEN + ("Too few answers came back to settle whether the order held{N2}."),
}

NUMBERS = [
    {"value": "{PRES_RHO}", "unit": "", "label": "Agreement of the brand order, first and second measurement",
     "source": "{ONE} is the same order; the plan asked for {BAR} or above"},
    {"value": "{DRIFT_TILE}", "unit": "", "label": "Agreement across the weeks, relative to two runs of one week",
     "source": "{DRIFT_TILE_SOURCE}"},
    {"value": "{FLOOR_STILL}", "unit": "", "label": "Rarely named brands still rarely named three weeks later",
     "source": "of {FLOOR_BELOW} brands below the floor the first time"},
]

NOTES_P1 = [
    "Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon, asked the same questions under the same model names, "
    "first on November 11, 2026 and again from {T5_FIRST}; {ANSWERED} of {CALLS} calls answered.",
    "Agreement is a correlation of each brand's rank within its own category, pooled over the five categories "
    "(headphones, skincare, cosmetics, cars and premium spirits); web search was off.",
]

KICKER_P2 = "WHAT WE FOUND AND WHAT IT MEANS"

FOUND = {
    "HOLD": "<b>The brand order held.</b> How often the models named each brand gave an order that agreed with the "
            "first measurement at {PRES_RHO}, well above the {BAR} I set before any answer existed, and each model "
            "on its own came in between {MODEL_MIN} and {MODEL_MAX}.",
    "HOLD_MOVED": "<b>The brand order held, and it moved a little.</b> The order agreed with the first measurement "
                  "at {PRES_RHO}, above the {BAR} the plan set. Single runs from different weeks agreed a bit less "
                  "than single runs from the same week ({DRIFT_SR} of the same-week level), more than noise would "
                  "explain.",
    "HOLD_MOVED_OPEN": "<b>The brand order held; some movement isn't ruled out.</b> The order agreed with the first "
                       "measurement at {PRES_RHO}, above the {BAR} the plan set. Single runs from different weeks "
                       "agreed a little less than single runs from the same week ({DRIFT_SR} of the same-week level): "
                       "too little to count as a change, too much to rule one out.",
    "HOLD_NODRIFT": "<b>The brand order held.</b> It agreed with the first measurement at {PRES_RHO}, against "
                    "the {BAR} the plan set before any answer existed. Single runs varied too much, or too few "
                    "models answered, to compare them across the weeks.",
    "PARTIAL": "<b>The brand order held in part.</b> It agreed with the first measurement at {PRES_RHO}, short of the "
               "{BAR} the plan set before any answer existed. Each model on its own came in between {MODEL_MIN} and "
               "{MODEL_MAX}.",
    "BROKE": "<b>The brand order changed.</b> It agreed with the first measurement at only {PRES_RHO}, under the "
             "{FALS} the plan named as the point where the order hasn't held.",
    "UNDET": "<b>The retest couldn't be settled.</b> {UNDET_REASON}",
}
FOUND_REDUCED = " {DROPPED} answered too few of the questions the second time and {DROPPED_VERB} left out of these numbers."
FOUND_SEARCH = ("<b>With web search on,</b> the order agreed at {S_RHO}, although those answers also depend on "
                "what the web said that day.")
FOUND_SEARCH_UNDET = "<b>With web search on,</b> too few answers came back to compare the weeks."
FOUND_SEARCH_NOT_SENT = ("<b>With web search on,</b> the weeks couldn't be compared: the budget limit stopped "
                         "part of the second measurement before it was sent.")
# the drift tile: the ratio is shown only when the test could read it
DRIFT_TILE_SOURCE = {
    "READ": "{ONE} means no more change than run-to-run noise",
    "NOISE": "runs varied too much to read this number",
    "OTHER": "too few models or runs to compute this number",
}
FOUND_PHI = {
    "CONFIRMED": "<b>The models' agreement about each brand held too,</b> at {PHI_RHO} over the {PHI_N} brands where "
                 "it could be measured both times. That's looser than the brand order, and still above the bar "
                 "the plan set for it.",
    "PARTIAL": "<b>The models' agreement about each brand held in part</b> (agreement {PHI_RHO} over {PHI_N} brands).",
    "FALSIFIED": "<b>The models' agreement about each brand didn't hold</b> (agreement {PHI_RHO} over {PHI_N} brands).",
    "UNDET": "<b>The models' agreement about each brand</b> couldn't be compared this time.",
}

MEANS = {
    "HOLD": "So a brand's standing in these models' answers was steady over three weeks, and a change between two "
            "measurements is worth a look only when it's bigger than what two runs of the same week already show. The "
            "three-month retest in February will tell whether that holds for longer.",
    "HOLD_MOVED": "A brand's standing is steady enough to track over a few weeks, but two measurements differ by "
                  "more than run-to-run noise. The test can't say whether the models changed behind their names. "
                  "Read a small move between months with care; the three-month retest in February will show how "
                  "much of it lasts.",
    "HOLD_MOVED_OPEN": "A brand's standing in these models' answers is steady enough to track over a few weeks. "
                       "Whether a small move between two measurements is more than noise can't be told yet; the "
                       "three-month retest in February asks again.",
    "HOLD_NODRIFT": "A brand's standing in these models' answers is steady over a few weeks. How big a change "
                    "between two measurements has to be before it means something isn't known yet; the three-month "
                    "retest in February asks again.",
    "PARTIAL": "One measurement of these models doesn't fully stand in for the next. Until the three-month retest "
               "in February, read a brand's month-to-month change with that in mind.",
    "BROKE": "On these models a single measurement doesn't predict the next one three weeks later, so a brand's "
             "month-to-month change can't be read on its own. The test can't say whether the models changed "
             "behind their names.",
    "UNDET": "Nothing can be said yet about how steady these measures are. The three-month retest in February "
             "asks again.",
}

HOW = ("Same questions, same three model names and the same settings as the first measurement, all fixed in a plan "
       "locked before the first answer: {CALLS} calls from {T5_FIRST}, {ANSWERED} answered. A test that compares every "
       "run of one week with every run of the other is designed to tell real change from noise.")

NOTES_P2 = [
    "Data: two collections under one locked plan; the brands are those of five registries fixed in earlier studies. "
    "Intervals and tests are in the paper. A check that reads curly apostrophes as straight ones {SQ_WORD}.",
    "Pre-registered at tag v0.45-prereg-r1 and deposited on OSF before the first call. Paper, data and code: "
    "osf.io/ec6wh, folder v45 (AIAS™ v0.45).",
]

SOURCE_LINE = ("Every number in this brief is read by code from the scoring run's verdicts file "
               "(osf/v45/v45_verdicts.json) and the S-Q comparison; none is typed.")

DISCLOSURES = {
    "conflicts_of_interest": (
        "The author is employed by a consumer-electronics company; it and its affiliates are named in the paper's "
        "Declarations. The headphones category includes one brand of the employer's group (Denon), found after the "
        "category was fixed. In cars, group subsidiaries supply components (tier 2/3) to several registry brands. "
        "A marketing company of the group (Cheil Worldwide) or its agency Iris has worked for Chevrolet, BMW, "
        "Bentley, Jack Daniel's and Eucerin. Every brand stays in the analysis as locked."),
    "held_out_brands": "No brand was added or dropped: the {BRANDS} brands are the registries fixed in earlier studies.",
    "ai_use": ("During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with study "
               "design, analysis and writing. The author reviewed and edited all content and takes full "
               "responsibility for it."),
    "independence": ("Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third "
                     "System does not accept compensation contingent on improving a brand's AI Availability Score."),
}
