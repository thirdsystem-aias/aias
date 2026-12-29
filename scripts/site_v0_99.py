#!/usr/bin/env python3
"""The site entry of v0.99 as files, for a site branch to copy after the author's yes: site_entries.json and SITE_PAGE.md. The site speaks as "we"; the employer is never named.
Written on December 25, 2026, before the lock and before any model was asked. Usage: site_v0_99.py --data DIR --out DIR"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "papers/v0_99"))
import texts_v0_99 as T  # noqa: E402
import values_v0_99 as V  # noqa: E402

a = argparse.ArgumentParser()
a.add_argument("--data", required=True), a.add_argument("--out", type=Path, required=True)
a = a.parse_args()
res = V.Result(a.data)
STOP = res.key in V.STOPS
f = lambda s: re.sub(r'"(.+?)"', r"“\1”", res.fill(s)).replace("'", "’")      # noqa: E731
TITLE, FOUND, SHORT = f(T.pick(T.TITLE, res)), f(T.pick(T.FOUND, res)), f(T.short(res))
STUDY, FOLDER, CODE, INDUSTRIES = "v0.99", "v99", "TS-BR-v0.99-r1", ["Skincare", "Cosmetics", "Clothing and department stores", "Kitchenware", "Household goods"]
PAPER = "Do a Brand Tracker's Questions Stand In for the Words Shoppers Typed Into Amazon? A Pre-Registered Test With Three AI Models"
TOPIC = "Whether our questions bring up the same brands as the words that shoppers typed into Amazon"
LABEL = {"yes": "CONFIRMED", "no": "FALSIFIED"}.get(res.key, "UNDETERMINED")
WORD = {"yes": "Yes", "no": "No", "cant": "Can’t tell"}.get(res.key, "No result")
rows = [{"id": "1", "name": "Our questions stand in for the words shoppers typed into Amazon", "role": "Main test",
         "value": f("No result: {{n_used}} of {{n_asked_num}} categories had enough answers" if STOP else "Order {{order}} (95% interval {{order_lo}} to {{order_hi}}). The typical brand's share moves by {{move}} points ({{move_lo}} to {{move_hi}})"),
         "bar": "Yes if the order is 0.70 or more with a lower end above 0.50, and the typical move is 15 points or less. No if the upper end of the order is under 0.70, or the lower end of the move is over 15.", "verdict": LABEL,
         "ask": "Do the brands come in the same order, and about as often, as for the words shoppers typed into Amazon’s search box?",
         "note": f("Too few answers, so there's no verdict." if STOP else "The answer changes {{odd}}." if res.odd else "")}]
if not STOP:
    rows += [{"id": "2", "name": "What is asked for moves the brands more than who words it", "role": "Second question", "value": f({"kind": "Yes", "writer": "The other way", "cant": "Can't tell"}[res.side] + ": {{kw}} (95% interval {{kw_lo}} to {{kw_hi}})"),
              "bar": "Yes if the whole interval is above 0, the other way if it’s below. It never changes the main result.", "verdict": {"kind": "CONFIRMED", "writer": "FALSIFIED"}.get(res.side, "UNDETERMINED"),
              "ask": "Is the gap larger between two kinds of question or between an Amazon shopper’s words and an AI’s?", "note": ""},
             {"id": "3", "name": "One of v0.80’s four question sets comes closest to the words of Amazon’s shoppers", "role": "Third question",
              "value": f("Not compared: our questions moved by {{day}} points between the two days, and the rule allows 5" if res.near == "moved" else ("Can't tell" if res.near == "none" else "Yes, the one by " + V.S.WRITERS[res.near]) + ": a lead of {{lead}} over the second (95% interval {{lead_lo}} to {{lead_hi}})"),
              "bar": "Named only if the whole interval of its lead over the second is above 0.", "verdict": "UNDETERMINED" if res.near in ("moved", "none") else "CONFIRMED", "ask": "Which way of writing questions comes closest to the words of Amazon’s shoppers?", "note": ""}]
GATE = f(" ".join(re.sub(r"\*\*(.+?)\*\*", r"\1", x) for x in [*(T.findings(res)[1:] if not STOP else T.findings(res)), "For a brand manager:", *T.todo(res)]))
RULE = ["The author takes responsibility for the publication.",
        "The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some may be in this study. The registration of our study v0.80 lists ties with brands in these categories. "
        "The group has also invested in or works with makers of the AI models measured here. The author’s employer had no role in this research. Amazon had no part in it either, and sells products under brands of its own in some of these categories. Third System sells brand diagnostics, and a yes would help to sell them.",
        "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts."]
LIMITS = f(T.LIMIT)
CAPTION = "“waterproof jackets for men. Which brands would you suggest? I’m in the US. Name five, one per line, names only.” The first four words are a search on Amazon."
INTRO = "The searches, the questions, the rules and the scorer were public before the first question was asked. The words for every ending were written before that too. We corrected a few after the result, and the study’s log quotes them."
# ---- from here on the same for both studies of this session
ENTRY = {"note": ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if res.madeup else "") + "DRAFT, not yet approved by the author. Copy into a site branch only after his yes. Every TO_FILL is open.",
         "plain.json": {STUDY: {"found": FOUND, "short": SHORT, "ind": INDUSTRIES}},
         "study-results.json": {STUDY: {
             "tableTitle": "One test" if len(rows) == 1 else "One main test and one second question" if len(rows) == 2 else "One main test and two more questions", "columns": ["Test", "Result and verdict"],
             "tableIntro": INTRO, "rows": rows, "gate": GATE, "limits": LIMITS, "tableCaption": CAPTION, "ruleTitle": "The author’s statement and interests", "ruleNote": "The interests are in the words of the report.", "rule": RULE,
             "records": [{"label": "Registration on GitHub", "href": f"https://github.com/thirdsystem-aias/aias/blob/{STUDY}-prereg-r1/osf/{FOLDER}/prereg/PRE_REGISTRATION_{STUDY.replace('.', '_')}.md", "note": "TO_FILL"}, {"label": "Paper, report and code on GitHub", "href": "TO_FILL", "note": "TO_FILL"},
                         {"label": "Data on OSF", "href": "https://osf.io/ec6wh/files/osfstorage", "note": f"Folder {FOLDER}"}],
             "models": [V.S.AI[m] if hasattr(V.S, "AI") else V.AI[m] for m in V.K.MODELS],
             "source": f"Source: Third System, AIAS™ {STUDY}, pre-registration tag {STUDY}-prereg-r1, scored once. Registration, answers and results: osf.io/ec6wh, folder {FOLDER}. Report {CODE}, SHA-256 TO_FILL. Paper, SHA-256 TO_FILL."}},
         "Studies list": {"id": STUDY, "date": "TO_FILL", "type": "Validity", "title": TITLE, "paperTitle": PAPER, "topic": TOPIC, "paper": "TO_FILL", "paperPages": "TO_FILL", "report": "TO_FILL", "reportPages": "TO_FILL", "found": FOUND}}
R = ENTRY["study-results.json"][STUDY]
page = ["> " + ENTRY["note"], "", f"# {TITLE}", "", f"AIAS™ {STUDY}. The paper: {PAPER}", "", "## In short", "", SHORT, "", f"## {R['tableTitle']}", "", INTRO, "", "| Test | Result |", "|---|---|",
        *(f"| **{r['name']}** ({r['role'].lower()}). {r['bar']} | {r['value']}. " + (f"**{WORD}.** " if i == 0 else "") + f"{r['note']} |" for i, r in enumerate(rows)), "", "**More on this result.** " + GATE, "", "**What it can’t show.** " + LIMITS, "", CAPTION, "", "## The author’s statement and interests", "", "\n\n".join(RULE), "", R["source"]]
page = "\n".join(page) + "\n"
s = re.split(r"(?<=[.?!]) (?=[A-Z])", SHORT)
assert 60 < len(FOUND) <= 160, (len(FOUND), FOUND)
assert 2 <= len(s) <= 11 and len(SHORT.split()) <= 258 and max(len(y.split()) for y in s) <= 45, (len(s), len(SHORT.split()), max(len(y.split()) for y in s))
assert not re.search("Samsung|Harman|Cheil|JBL|SDS", page + json.dumps(ENTRY)) and "{{" not in page
a.out.mkdir(parents=True, exist_ok=True)
(a.out / "site_entries.json").write_text(json.dumps(ENTRY, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
(a.out / "SITE_PAGE.md").write_text(page, encoding="utf-8")
print("site:", len(FOUND), "characters;", len(s), "sentences,", len(SHORT.split()), "words")
