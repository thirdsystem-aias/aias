"""AIAS 5.0 release report (the final validated release; Tier 1 Flagship, report design system v2): content,
managerial register (findings, no hypothesis labels, no verdict words). DRAFT, pre-data (branch aias-5.0-draft,
Thu Nov 26, 2026). Not built, not published.

Tokens (papers/aias_5_0/tokens_aias5.py): {{L:KEY}} is a value that exists today, copied by
papers/aias_5_0/sources_aias5.py from the cited locked file at the cited commit; {{P:KEY}} is a placeholder for an
input that does not exist yet. No number is typed: the tests fail on a typed number in this module
(papers/aias_5_0/tests/test_tokens_aias5.py). A dict with "requires" is kept only when its flags hold in the
values file written at the 5.0 data lock.

Register rules applied (as the AIAS 3.0 report content, reports/aias3_release_report_content.py @ 6f27101): one
chart per finding, chart titles never repeat or paraphrase the finding title; the employer and its affiliates are
not named (the small-print COI carries the paper's Declarations items in employer-neutral words); AI-use statement
verbatim; small-print notes and a Disclosures block; no held study; no part name is pre-assigned to 5.0 (it is
{{P:PART5_NAME}}, whichever part passes third; claude/messaging-standard.md).
Builder (to fork after the data lock, not before): the AIAS 3.0 report builder, once it exists.
"""

REPORT_CODE = "{{P:REPORT_CODE}}"   # Pablo's call
TIER = 1                            # CLAUDE.md: Tier 1 Flagship includes the AIAS 3.0 to 5.0 releases
COVER = "{{P:COVER_IMAGE}}"         # photo library: the AIAS 5.0 image is "Round atrium" (claude/photo-library-v2-prompt.md)

TITLE = "{{P:N_SCORES_CAP}} Readings, Tested"     # working title; Pablo's call
DECK = "AIAS™ 5.0, the final validated release: {{P:N_SCORES}} scores, tested together, over time and against later demand"

STANDFIRST = [
    "AIAS™ 5.0 completes the measurement. It adds {{P:PART5_NAME}} and asks of all {{P:N_SCORES}} scores what a measure "
    "needs beyond being separate: do they hold over three months, and do they say anything about where demand goes "
    "next? {{P:REPORT_HEADLINE}}",
]

GLANCE_NUMBERS = [
    {"value": "{{P:T6_PRES_RHO}}", "unit": "",
     "label": "Rank correlation of Presence with itself three months later",
     "source": "{{P:T6_PRES_N}} brands"},
    {"value": "{{P:DIS_N}}", "unit": "",
     "label": "Brands rated on all {{P:N_SCORES}} scores",
     "source": "of {{L:cov.units}} brands in five categories"},
    {"value": "{{L:t5.calls}}", "unit": "",
     "label": "Questions asked of the models in each wave",
     "source": "the same at every wave"},
]

MEASURED = ("Three models, the newest flagship of three providers at the first wave, asked the same questions three "
            "times over three months, search off for the scores. {{L:cov.units}} brands in headphones, skincare, "
            "cosmetics, cars and spirits. Plan, scorer and deviations record: {{P:DEPOSIT}}, registration "
            "{{P:PREREG_ID}}.")

SUMMARY = [
    "AIAS™ describes how AI answers treat a brand in parts, each its own score from 0 to 100: how often AI names "
    "the brand (Presence), how evenly different models name it (Consistency), across how many buying situations "
    "(Coverage), and {{P:N_LATER_PARTS}} released after them.",
    "{{P:REPORT_HEADLINE}} {{P:CAL_COMPOSITE_SENTENCE}}",
]

INTRO_LEAD = ("A score earns its place by being separate from the others. It earns trust by holding still when "
              "nothing changes and by pointing to something that happens later.")

INTRO = [
    "Every part of AIAS passed its own pre-set test before it was released. This release asks the remaining "
    "questions of the whole set: how the {{P:N_SCORES}} scores sit together, whether they hold over three months on the same "
    "models, and whether they say anything about where people's searches went next.",
    "{{P:PART5_SENTENCE}}.",
]

MEASURED_HEAD = "What we measured"
MEASURED_PARAS = [
    "Brands. The {{L:cov.units}} brands of five category studies, unchanged since their first wave in May 2026.",
    "Waves. The same questions to the same three models in November, December and February, under one design.",
    "Rules. Two scores count as separate when the rank correlation of their brand orders within each category is "
    "at most {{L:cov.band.conf}}. A score holds over time when its brand order keeps a rank correlation of "
    "{{L:t5.bar.conf}} or more.",
]

CHARTS = {
    "report_fig_01_calibration.pdf": {
        "title": "Rank correlation of each candidate combined score with Presence",
        "subtitle": "{{P:CAL_N_CANDIDATES}} candidates against the pre-set line",
        "data": "{{P:FIG_CALIBRATION}}"},
    "report_fig_02_five_scores.pdf": {
        "title": "Rank correlations within category for every pair of scores",
        "subtitle": "{{P:DIS_N}} brands rated on all {{P:N_SCORES}}",
        "data": "{{P:FIG_DISSOCIATION}}"},
    "report_fig_03_stability.pdf": {
        "title": "Brand ranks in November against the same ranks in February",
        "subtitle": "{{P:T6_PRES_N}} brands; same three models",
        "data": "{{P:FIG_STABILITY}}"},
    "report_fig_04_search.pdf": {
        "title": "Change in search interest against the November score, by category",
        "subtitle": "Four weeks ending {{L:pv.s2.window_end}} against the four weeks ending in early November",
        "data": "v0.43 Stage 2 verdicts with the component amendments"},
    "report_fig_05_sales.pdf": {
        "requires": ["KEEPA_RUN"],
        "title": "Amazon sales rank movement against the November score",
        "subtitle": "One licensed month of sales-rank data",
        "data": "v0.43 Keepa amendment outputs"},
}

FINDINGS = [
    {"title": "The readings side by side, unless one number earns it",
     "chart": "report_fig_01_calibration.pdf",
     "caption": "Each bar a candidate way of combining the scores; line: the pre-set limit above which a combined "
                "score only repeats Presence. Source: {{P:DEPOSIT}}.",
     "body": ["{{P:CAL_COMPOSITE_SENTENCE}}"]},
    {"title": "What each score tells that the others do not",
     "chart": "report_fig_02_five_scores.pdf",
     "caption": "Each cell a pair of scores; shading: the pre-set band for separate scores. Source: {{P:DEPOSIT}}.",
     "body": ["{{P:DIS_SENTENCE}}"]},
    {"title": "Three months later, on the same models",
     "chart": "report_fig_03_stability.pdf",
     "caption": "Each dot a brand; its rank in November and in February. Source: {{P:T6_PREREG_ID}}.",
     "body": ["{{P:T6_PARTS_SENTENCE}}", "{{P:T6_PANEL_SENTENCE}}"]},
    {"title": "Where searches went next",
     "chart": "report_fig_04_search.pdf",
     "caption": "Each dot a brand; change in US search interest against its November score. Source: v0.43.",
     "body": ["{{P:PRED_S2_SENTENCE}}", "{{P:PRED_SNAP_SENTENCE}}"]},
    {"requires": ["KEEPA_RUN"],
     "title": "And where sales rank went",
     "chart": "report_fig_05_sales.pdf",
     "caption": "Each dot a brand with a licensed sales-rank series. Source: v0.43 amendment.",
     "body": ["{{P:KEEPA_SENTENCE}}"]},
]

SCORED_HEAD = "The pre-set tests, scored"
SCORED_INTRO = ("Each test, its bar and the wording of every possible headline were registered before the data they "
                "read. Results use the pre-set words and were computed once by the locked scoring scripts.")
SCORED_ROWS = [
    {"row": ["01", "The {{P:N_SCORES}} scores, calibrated and compared on the same brands", "{{P:DIS_VERDICT}}"]},
    {"row": ["02", "Presence keeps its brand order over three months", "{{P:T6_PRES_V}}"]},
    {"row": ["03", "Consistency keeps its brand order over three months", "{{P:T6_CONS_V}}"]},
    {"row": ["04", "No change beyond run-to-run noise", "{{P:T6_DRIFT_V}}"]},
    {"row": ["05", "November Presence points to the change in search interest", "{{P:PRED_S2_PRESENCE_V}}"]},
    {"requires": ["DISC_RUN"],
     "row": ["06", "The scores are separate from Mental and Physical Availability", "{{P:DISC_SENTENCE}}"]},
    {"requires": ["!DISC_RUN"],
     "row": ["06", "The scores are separate from Mental and Physical Availability", "Not yet measured"]},
]

LIMITS_HEAD = "Limitations"
LIMITS = [
    "Three models, one per provider, in US English, search off, on five categories whose brands were fixed in May "
    "2026. The same model names are not proof of the same models across waves.",
    "{{P:T6_PANEL_SENTENCE}}",
    "One outcome, search interest, over one horizon. {{P:KEEPA_SENTENCE}}",
    {"requires": ["SENTIMENT_IN"], "text": "{{P:LABELS_SENTENCE}}"},
]

NEXT_HEAD = "What's next"
NEXT = [
    "The programme's final construct-validity synthesis follows this release.",
    "Plan, scorer, outputs and deviations record: {{P:DEPOSIT}}. Code: github.com/thirdsystem-aias/aias, tag "
    "{{P:PREREG_TAG}}.",
]

DISCLOSURES = {
    "conflicts_of_interest": "The author is employed by a consumer-electronics company. This release selects no "
                             "brands: it reads scores computed on five registries fixed in earlier studies, each "
                             "with its own conflict-of-interest handling. Denon, which replaced a group-owned "
                             "headphone brand before the headphones study was locked, has itself been owned by a "
                             "subsidiary of the company's group since September 23, 2025, which was noticed on "
                             "November 10, 2026; it stays in the analysis. Group subsidiaries supply components "
                             "(audio systems, battery cells, displays) to several brands in the car registry, a "
                             "non-competitive relationship disclosed without restriction. A group advertising "
                             "affiliate or its agency has worked for five registry brands (Chevrolet, BMW, Bentley, "
                             "Jack Daniel's and Eucerin); they stay in every analysis. The company had no role in "
                             "this work; it and its affiliates are named in the paper's Declarations.",
    "held_out_brands": "No brand was held out. The registries are those of the five category studies, unchanged.",
    "ai_use": "During the preparation of this work the author used AI tools (Anthropic's Claude) to assist with "
              "study design, analysis and writing. The author reviewed and edited all content and takes full "
              "responsibility for it.",
    "independence": "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Every "
                    "result was computed once by a locked scoring script from locked study files.",
}

CLOSING_STATEMENT = ["{{P:REPORT_HEADLINE}}"]
