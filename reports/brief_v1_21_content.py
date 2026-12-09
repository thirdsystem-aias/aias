"""
Text of the Sentiment redesign brief (TS-BR-v1.21-r1). Managerial register: plain findings, no hypothesis labels.
Every number is a {KEY} placeholder filled by reports/build_brief_v1_21.py from brief_v1_21_values.py (unknown key
-> KeyError). Note markers are {N1}, {N2}, ... (small_print.NoteSeq, numbered per page).
Voice: claude/book-voice-guide.md (checked with _runner_tmp/voice/voice_check.py, 0 HARD).
"""

TITLE = "A redesigned Sentiment measure still leans toward the brands AI names most"
KICKER = "BRIEF · SENTIMENT REDESIGN"
RUNNING_LABEL = "AIAS™ Methodology v1.21 · December 2026"

STANDFIRST = ("We rebuilt Sentiment so it compares brands named in the same AI answer{N1}. Two AI judges from "
              "different providers agree on it{N2}, and brands keep their order from one wave to the next{N3}. Its "
              "overlap with Presence landed between the plan's two lines, which the plan reads as a fail, so "
              "Sentiment won't become a separate part of the AIAS™ score.")

NUMBERS = [
    {"value": "{ALPHA}", "unit": "", "label": "Agreement between two AI judges",
     "source": "Krippendorff's alpha; {WINDOWS} passages"},
    {"value": "{H4}", "unit": "", "label": "Brand order kept between waves",
     "source": "Rank correlation; {H4_N} brands"},
    {"value": "{H2}", "unit": "", "label": "Overlap with Presence",
     "source": "Between the {BAND_LO} and {BAND_HI} lines; {H2_N} brands"},
]

NOTES_P1 = [
    "Every pair of brands named in one answer is a head-to-head, and the brand whose passage the judge rated more "
    "warmly wins. A Bradley–Terry fit turns a category's head-to-heads into one strength per brand: {PAIRS_T5} "
    "comparisons, {RATED} of {BRANDS} brands rated.",
    "Ordinal agreement between Claude Opus 5.5 and GPT-6.1 Sol on {WINDOWS} passages (the plan required at least "
    "{ALPHA_MIN}); the two judges' brand orders correlated at {BRHO} ({BRHO_N} brands; required {BRHO_MIN}).",
    "Within-category rank correlation of each brand's strength between the fourth and fifth waves: {H4} ({H4_N} "
    "brands). Shuffling the brands inside each answer gives {SHUF} on average.",
]

# ---------------------------------------------------------------- page 2
KICKER_P2 = "WHAT WE FOUND AND WHAT IT MEANS"

SECTIONS = [
    ("What we found", [
        "<b>The judges agree.</b> Two AI judges from different providers rated how warmly each passage describes a "
        "brand. They agreed closely ({ALPHA} on passages, {BRHO} on brand order), and the primary judge's lean "
        "toward answers from its own provider stayed inside the plan's limit.",
        "<b>The order holds.</b> Brands kept their order from the fourth wave to the fifth ({H4}).",
        "<b>Tone and Consistency barely move together.</b> Tone has almost nothing to do with how evenly the models "
        "name a brand ({H3}).",
        "<b>The overlap with Presence lands in between.</b> Within each category, the brands the models name more "
        "often still win more of their comparisons. The correlation with Presence was {H2}. The plan counts "
        "{BAND_LO} or below as separate and {BAND_HI} or above as overlapping, and the 95% interval ({H2_LO} to "
        "{H2_HI}) reaches past both lines. The plan reads a result between the lines as a fail.",
        "<b>The redesign didn't lower the overlap.</b> The first Sentiment score, measured again on the same "
        "answers, came out at {SREF}, below the new measure, after reaching {V120_T3} at an earlier wave. One "
        "wave can't tell whether that drop is real, and the first score plays no part in the result.",
        "<b>One check reads differently.</b> Counting only brands compared in at least {F10_FLOOR} answers, the overlap "
        "falls to {F10} ({F10_N} brands), under the {BAND_LO} line. The plan set {N_SENS} such checks beside the "
        "result, and none of them can change it.",
    ]),
    ("What it means for a marketer", [
        "How AI answers describe a brand next to its rivals can be read consistently, and the reading holds from "
        "one wave to the next. It still leans toward the brands the models already name more often, so a separate "
        "Sentiment number would partly repeat Presence. Read tone as part of the Presence picture. The ratings come "
        "from AI judges and haven't been checked against human readers.",
    ]),
    ("How the result was reached", [
        "The first Sentiment score averaged a brand's tone over every answer that named it, and its overlap with "
        "Presence crossed the line at one of three waves. This study replaced it once with a measure that compares "
        "brands only inside the same answer, so both brands in a comparison share the answering model, the "
        "question and the answer's register. The measure, the judges, the lines and the pass rule were fixed "
        "before any answer of the test wave existed. Every main test had to pass, and the overlap with Presence "
        "fell between the lines, so Sentiment didn't pass.",
    ]),
    ("What comes next", [
        "This was the last Sentiment redesign. Sentiment doesn't enter the AIAS™ score and is reported as part of "
        "Presence. The studies that were to compare the AI judges with human readers were closed with this result, "
        "so Sentiment stays an AI-judged description.",
    ]),
]

NOTES_P2 = [
    "Data: archived answers, no new collection. At the fifth wave, {N_MODELS} AI models answered questions in "
    "{N_CATS} categories, giving {WINDOWS} passages about named brands. Claude Opus 5.5 and GPT-6.1 Sol each rated every "
    "passage on a five-point scale: {RECORDS} stored judge records, {SPEND}. The retest used the fourth wave's "
    "stored ratings. Correlations are Spearman rank correlations within category.",
    "Pre-registered at tag v1.21-prereg-r1 and deposited on OSF before the first judge call. Data and code: "
    "osf.io/ec6wh, folder methodology/v1_21. Paper: Co-Mention Tone, a Redesigned Sentiment Measure for AI Answers "
    "about Brands (AIAS™ Methodology v1.21).",
]

SOURCE_LINE = ("Every number in this brief is read by code from the study's output files "
               "(osf/methodology/v1_21/outputs/v1_21_verdicts.json and its companions); none is typed.")

DISCLOSURES = {
    "conflicts_of_interest": (
        "The author is employed by a consumer-electronics company; it and its affiliates are named in the paper's "
        "Declarations. The headphones registry includes Denon, which has belonged to the employer's group since "
        "September 23, 2025 (through Harman International); it had replaced AKG, another group brand, before that "
        "study's lock, and its group ownership was noticed only on November 10, 2026. No passage of the test wave "
        "names Denon, so the results without it are the same. In cars, group subsidiaries supply components "
        "(tier 2/3) to several registry brands. {CHEIL} These brands stay in every analysis as locked; without "
        "them and Denon the overlap with Presence is {SCOI}, with the same result."),
    "held_out_brands": ("No brand was held out or added: the study re-read answers about the brands of registries "
                        "fixed in earlier studies."),
    "ai_use": ("During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with "
               "study design, analysis and writing. The author reviewed and edited all content and takes full "
               "responsibility for it."),
    "independence": ("Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third "
                     "System does not accept compensation contingent on improving a brand's AI Availability Score."),
}
