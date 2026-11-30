"""AIAS 4.0 release report (Tier 1 Flagship, report design system v2): content, managerial register (findings, no
hypothesis labels, no verdict words). DRAFT, pre-data (branch aias-4.0-draft, Thu 2026-11-26). Not built, not
published.

Tokens (papers/aias_4_0/tokens_aias4.py): {{L:KEY}} is a value that exists today, copied by
papers/aias_4_0/sources_aias4.py from the cited locked file at the cited commit; {{P:KEY}} is a placeholder for an
input that does not exist yet; {{X:KEY}} is wording that depends on the part AIAS 4.0 adds (Grounding in line,
under a release pre-registration that runs only if Grounding's gate returns PASS; Sentiment only if it does not, if
Sentiment's gate passes, and under a release pre-registration of its own). No number is typed: the tests fail on a
typed number in this module. A dict with "requires" is kept only when its flags hold in the values file.

Register rules applied: one chart per finding, and a chart title says what is plotted and never repeats or
paraphrases its finding's title (CLAUDE.md, Nov 9, 2026); the employer and its affiliates are not named (the
small-print COI carries every item of the paper's Declarations in employer-neutral words, as the AIAS 3.0 draft);
AI-use statement verbatim; no held study.
Builder (to fork after the data lock and never before): the AIAS 3.0 report builder once it exists, else
reports/build_report_aias6_preview.py with reports/ts_layout.py, reports/small_print.py and reports/report_code.py
from branch preview-6.0-draft.
"""

REPORT_CODE = "{{P:REPORT_CODE}}"   # Pablo's call
TIER = 1                            # CLAUDE.md: Tier 1 Flagship includes the AIAS 3.0 to 5.0 releases
COVER = "{{P:COVER_IMAGE}}"         # photo library series image for AIAS 4.0; Pablo's call

TITLE = "{{X:REPORT_TITLE}}"        # working title; Pablo's call
DECK = "{{X:DECK}}"

STANDFIRST = [
    "AIAS™ 4.0 adds a fourth score to Presence, Consistency and Coverage. {{X:PART}} measures "
    "{{X:PLAIN_DEF}}. {{P:REPORT_HEADLINE}}",
]

GLANCE_NUMBERS = [
    {"value": "{{P:DIS_JOINT}}", "unit": "",
     "label": "How far {{X:PART_LC}} follows the three released scores together",
     "source": "{{P:DIS_N}} brands on all four; separate at {{L:a.band.conf}} or less"},
    {"value": "{{P:CAL_SHARE_RATED}}", "unit": "",
     "label": "Share of brands named often enough to rate for {{X:PART_LC}}",
     "source": "of {{L:a.units}} brands in five categories"},
    {"value": "{{P:CAL_RHO_AP_VALUE}}", "unit": "",
     "label": "Rank correlation of the named combined score with Presence",
     "source": "against the pre-set line"},
]

MEASURED = ("Claude Fable 5.2, GPT-6 Astra and Gemini 4 Argon, the newest flagship of three providers at the "
            "fourth wave. {{X:PART}} from the same week's answers ({{X:CONDITION}}), for {{L:a.units}} brands in "
            "headphones, skincare, cosmetics, cars and spirits. Plan, scorer and deviations record: {{P:DEPOSIT}}, "
            "pre-registration {{P:PREREG_TAG}}.")

SUMMARY = [
    "AIAS™ describes how AI answers treat a brand in parts, each its own score from 0 to 100. Presence (AIAS 1.0) is "
    "how often AI names the brand; Consistency (AIAS 2.0) is how evenly different models name it; Coverage "
    "(AIAS 3.0) is whether the naming spreads across buying situations. {{X:PART}} is the fourth: "
    "{{X:PLAIN_DEF}}.",
    "{{P:REPORT_HEADLINE}} No single AIAS number per brand is published unless a combined score passes its "
    "pre-set tests. {{P:CAL_COMPOSITE_SENTENCE}}",
]

INTRO_LEAD = "Two brands can be named equally often, evenly and across the same situations, and still differ in {{X:PLAIN_DEF}}."

INTRO = [
    "{{X:PART}} became the fourth released part after it passed its own pre-set test. {{X:PART}}'s record: "
    "{{X:PAPER_A}}",
    "{{X:PAPER_B}}",
    "This release sets out how {{X:PART_LC}} sits beside the three released scores, on the same brands and week.",
]

MEASURED_HEAD = "What we measured"
MEASURED_PARAS = [
    "Brands. The {{L:a.units}} brands of five category studies (headphones, skincare, cosmetics, cars and "
    "spirits), unchanged since their first wave in May 2026.",
    "Scores. Presence, Consistency and Coverage as AIAS 3.0 released them, and {{X:PART_LC}}: {{X:DEF}}.",
    "Rules. Two scores count as separate when the rank correlation of their brand orders within each category is "
    "at most {{L:a.band.conf}}, and as overlapping at {{L:a.band.fals}} or above. A new score must also be "
    "separate from the released scores taken together.",
]

CHARTS = {
    "report_fig_01_gate.pdf": {
        "title": "Rank correlation of the {{X:PART_LC}} score with each released score, first and second test",
        "subtitle": "Shaded: separate at {{L:a.band.conf}} or below",
        "data": "the part's Paper A verdict file and its second test's output (I1)"},
    "report_fig_02_retest.pdf": {
        "title": "Brand ranks on {{X:PART_LC}}, three weeks apart",
        "subtitle": "Brands rated in both weeks, within category",
        "data": "I1 (the part's retest output)"},
    "report_fig_03_four_scores.pdf": {
        "title": "Rank correlations within category of {{X:PART_LC}} with each released score and with all three",
        "subtitle": "{{P:DIS_N}} brands rated on all four",
        "data": "{{P:FIG_DISSOCIATION}}"},
    "report_fig_04_calibration.pdf": {
        "title": "Rank correlation of each candidate combined score with Presence",
        "subtitle": "{{P:CAL_N_CANDIDATES}} candidates against the pre-set line",
        "data": "{{P:FIG_CALIBRATION}}"},
    "report_fig_05_search_interest.pdf": {
        "requires": ["PRED_RESULT"],
        "title": "Change in search interest against the November {{X:PART_LC}} score",
        "subtitle": "Four weeks ending {{L:pv.s2.window_end}} against the four weeks ending in early November",
        "data": "v0.43 Stage 2 verdicts with the amendment for the part"},
}

FINDINGS = [
    {"title": "{{X:PART}} is a fourth reading of a brand",
     "chart": "report_fig_01_gate.pdf",
     "caption": "Dot: rank correlation within category; shaded: the pre-set band for separate scores. Source: "
                "{{X:PART}}'s studies ({{X:VERSIONS}}).",
     "body": ["{{X:PAPER_A}}", "{{X:PAPER_B}}"]},
    {"title": "How steady the new score is over three weeks",
     "chart": "report_fig_02_retest.pdf",
     "caption": "Each dot a brand rated in both weeks. Source: {{X:PART}}'s second test.",
     "body": ["{{P:PART_RETEST_SENTENCE}}"]},
    {"title": "Four scores on the same brands",
     "chart": "report_fig_03_four_scores.pdf",
     "caption": "Rank correlations within category of {{X:PART_LC}} with each released score and with all three, with the pre-set band. Source: "
                "{{P:DEPOSIT}}.",
     "body": ["{{P:DIS_RHO_COV_X}} {{X:OVERLAP_NOTE}}", "{{P:DIS_PREVIEW_SENTENCE}}", "{{P:REPORT_HEADLINE}}"]},
    {"title": "How the four scores are reported together",
     "chart": "report_fig_04_calibration.pdf",
     "caption": "Each bar a candidate way of combining the scores; line: the pre-set limit above which a combined "
                "score only repeats Presence. Source: {{P:DEPOSIT}}.",
     "body": ["{{P:CAL_COMPOSITE_SENTENCE}}"]},
    {"requires": ["PRED_RESULT"],
     "title": "{{X:PART}} and where search interest went next",
     "chart": "report_fig_05_search_interest.pdf",
     "caption": "Each dot a brand; change in US search interest against its November score. Source: v0.43.",
     "body": ["{{P:PRED_SENTENCE}}"]},
]

SCORED_HEAD = "The pre-set tests, scored"
SCORED_INTRO = ("Each test, its bar and the wording of every possible headline were deposited before the data they "
                "read. Results use the pre-set words and were computed once by the locked scoring scripts.")
SCORED_ROWS = [
    {"row": ["01", "{{X:PART}} passes its own separability test", "{{P:PART_GATE}}"]},
    {"row": ["02", "{{X:PART}} keeps its brand order over three weeks", "{{P:PART_RETEST_SENTENCE}}"]},
    {"row": ["03", "{{X:PART}} adds to Presence, Consistency and Coverage taken together", "{{P:DIS_VERDICT}}"]},
    {"row": ["04", "A combined score of the four", "{{P:CAL_COMPOSITE_SENTENCE}}"]},
]

LIMITS_HEAD = "Limitations"
LIMITS = [
    "One week of answers from three models, one per provider, in US English, on five categories whose brands were "
    "fixed in May 2026. Answers change between model versions.",
    "{{X:LIMIT}}",
    "Only brands named often enough are rated; the brands rated on all four scores lean to well-named brands.",
    "Separate is not the same as valid: {{P:PRED_SENTENCE}}",
    "{{P:APOS_SENTENCE}}",
]

NEXT_HEAD = "What's next"
NEXT = [
    "{{X:FUTURE}} The next release, AIAS 5.0, adds the remaining part if its test passes.",
    "Plan, scorer, outputs and deviations record: {{P:DEPOSIT}}. Code: github.com/thirdsystem-aias/aias, tag "
    "{{P:PREREG_TAG}}.",
]

DISCLOSURES = {
    "conflicts_of_interest": "The author is employed by a consumer-electronics company. This release selects no "
                             "brands: it reads scores computed on five registries fixed in earlier studies, each "
                             "with its own conflict-of-interest handling. Denon, which replaced a group-owned "
                             "headphone brand before the headphones study was locked, has itself been owned by a "
                             "subsidiary of the company's group since September 23, 2025, which was noticed on "
                             "November 10, 2026; it stays in the analysis, and the release's results are also "
                             "computed without it. Group subsidiaries supply components (audio systems, battery "
                             "cells, displays) to several brands in the car registry, a non-competitive "
                             "relationship disclosed without restriction. A group advertising affiliate or its "
                             "agency has worked for five registry brands (Chevrolet, BMW, Bentley, Jack Daniel's "
                             "and Eucerin); they stay in every analysis. The company had no role in this work; it "
                             "and its affiliates are named in the paper's Declarations.",
    "held_out_brands": "No brand was held out. The registries are those of the five category studies, unchanged.",
    "ai_use": "During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with "
              "study design, analysis and writing. The author reviewed and edited all content and takes full "
              "responsibility for it.",
    "independence": "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Every "
                    "result was computed once by a locked scoring script from locked study files.",
}

CLOSING_STATEMENT = ["{{P:REPORT_HEADLINE}}"]
