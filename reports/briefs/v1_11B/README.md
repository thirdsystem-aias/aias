# TS-BR-v1.11B-r1 (Sentiment Paper B brief): build notes

Built 2026-12-30 against the report design system v2 layer as it stands on branch `brief-ranking-close`
(`reports/ts_layout.py`, `reports/small_print.py`, `reports/report_code.py`, `scripts/chart_style.py`,
`brand/report_specs.json`, `brand/third_system_brand.json`); those files are not copied to this branch, whose
brand files are older. To rebuild: copy the four sources here into that layer (reports/ and scripts/), put
`results_primary_final.json` and `results_part2_final.json` under `osf/methodology/v1_11/paperB/analysis/`, then

    AIAS_ROOT=$PWD python3 scripts/build_chart_brief_v1_11B.py
    AIAS_ROOT=$PWD python3 reports/build_brief_v1_11B.py

Pre-flight PASS; smallest text 6.5 pt; 71 digit groups traced to the provenance file. Report code TS-BR-v1.11B-r1
is not yet in the catalogue (brand/report_specs.json report_catalogue): add it with the PDF's SHA-256 when the
brief is approved. Rendered here with Akkurat Pro Regular, Light, Bold and Italic; Bold stands in for BoldItalic
(not used on these pages).
