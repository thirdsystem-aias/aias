#!/usr/bin/env python3
"""The site entry of v1.46 for every ending, written on December 25, 2026, before the study was scored: site_entries.json and SITE_PAGE.md, for a site branch to copy after the
author's yes. Third System speaks as we, and the employer is never named. Numbers come from papers/v1_46/values_v1_46.py, the fixed sentences from the registration.
Usage: site_v1_46.py --data DIR --out DIR [--released]"""
import argparse
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path[:0] = [str(Path(__file__).resolve().parents[1] / "papers/v1_46"), str(Path(__file__).resolve().parents[1] / "reports")]
import brief_v1_46_content as C  # noqa: E402
import kit_v1_46 as T  # noqa: E402
import texts_v1_46 as P  # noqa: E402
import values_v1_46 as V  # noqa: E402

PAPER = "Share of Answers or Share of Mentions? A Pre-Registered Re-Analysis of Two Ways to Count a Brand in AI Answers"
FOUND = {"C": "With other questions, share of mentions moved less than share of answers, set against the gaps between brands: {{ratio}} times as much ({{ci}}).",
         "F": "Set against the gaps between brands, share of mentions didn't move 10% less than share of answers: {{ratio}} times as much ({{ci}}).",
         "U": "Undetermined: set against the gaps between brands, share of mentions moved {{ratio}} times as much as share of answers ({{ci}}).",
         "X": "Undetermined: too few categories had enough brands to compare a brand's share of mentions with its share of answers."}
OPEN = "When other questions are asked, a brand's share of AI answers moves. Share of mentions is another way to count: the brand's part of all the mentions that listed brands get. We counted 1,584 public answers again to see whether it moves less. "
MID = {"C": "It moved {{ratio}} times as much, compared with how far apart brands stand. That could be {{ci}}, and our bar was 0.90, so the test is confirmed. ",
       "F": "It moved {{ratio}} times as much, compared with how far apart brands stand. That could be {{ci}}, all of it above our bar of 0.90, so the test is falsified. ",
       "U": "It moved {{ratio}} times as much, compared with how far apart brands stand. That could be {{ci}}, and our bar was 0.90. The result is undetermined. ",
       "X": "Only {{n}} of the eight categories had enough brands, and our rule asks for six. By that rule there's no answer, and we draw nothing from the rest. "}
USE = {"C": "We'd print it only to hold a brand's number against one from other questions, with the share of answers and the number of listed brands an answer beside it. This says nothing on who wrote the questions. ", "F": "We keep the share of answers and add nothing. ", "U": "We keep the share of answers. ", "X": "We keep the share of answers. "}
ORDER = "Share of mentions can't change the order of brands inside one set of questions, and it hides how often an answer names the brand. "
GROUP = "This is one of {{GROUP_N}} studies that make no new calls, all listed at osf.io/ec6wh, folder {{GROUP_FOLDER}}."
BAR = "Holds if the figure is 0.90 or less, the 95% interval ends below 1 and at most three points fewer pairs of brands are told apart. Fails if the whole interval is above 0.90."
RULE = ["The author takes responsibility for the publication.",
        "The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some of those brands are in this study. The group sells headphones, owns one of the 16 headphone brands counted here, and supplies parts to several of the car brands. "
        "It has also invested in or works with makers of the AI models measured. The author's employer had no role in this research. Third System sells brand diagnostics, and a steadier number would help that offer.",
        "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts."]


def entries(res):
    h, reg, f = res.h, res.reg, lambda s: T.curly(T.fill(s, res)[0].strip())      # noqa: E731
    why = C.WHY[P.why(res)] + (C.WHY_LESS if P.less_u(res) else "") if h == "U" else ""
    short = f(OPEN + MID[h] + (why + " " if why else "") + USE[h] + ORDER + GROUP)
    if h == "X":
        value, gate = f("{{n}} of eight categories, and the rule asks for six"), f(reg["U"] + " " + C.PLAIN + " " + reg["ALONE"])
    else:
        value = f("{{ratio}} (95% interval {{ci}})")
        s = P.small(res) if h == "F" else ""
        gate = f(" ".join([reg[h], *([] if h == "C" else [C.PLAIN]), *([why] if why else []), *([{"less": "The whole range is below 1, so share of mentions moves a little less.", "more": "The whole range is above 1, so share of mentions moves more."}[s]] if s else []),
                           "Share of mentions tells apart {{sep_mentions}} of the pairs of brands, and share of answers {{sep_share}}.", *(["Run {{n_sides}} other ways, the figure lies on the other side of the bar in {{n_else}} of them: {{elsewhere}}."] if res.elsewhere else []), "Without headphones and cars it's {{tied}}.",
                           "Share within each answer, the count that ran level with share of mentions when we chose, has {{within}} ({{within_ci}}), without a verdict.", reg["ALONE"]]))
    e = {"note": ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if res.madeup else "") + "DRAFT, not yet approved by the author. Copy into a site branch only after his yes. Every TO_FILL is open.",
         "plain.json": {T.STUDY: {"found": f(FOUND[h]), "short": short, "ind": []}},
         "study-results.json": {T.STUDY: {
             "tableTitle": "One test", "columns": ["Test", "Result and verdict"], "tableIntro": T.curly("The answers were public before this study, and we had seen them. The rules and the scorer were public before the scoring. The text for every possible result was written before it too, and corrections made after it are in the study's log (Entry 3)."),
             "rows": [{"id": "1", "name": "Share of mentions moves at least 10% less than share of answers", "role": "Main test", "value": value, "bar": T.curly(BAR), "verdict": "UNDETERMINED" if h == "X" else res.m["word"],
                       "ask": "When another set of questions is asked, does a brand\u2019s share of mentions move less than its share of answers?", "note": f(GROUP)}],
             "gate": gate, "tableCaption": T.curly("The figure is the move of the share of mentions divided by the move of the share of answers, each set against the gaps between brands. At 1 the two move alike."),
             "ruleTitle": T.curly("The author's statement and interests"), "ruleNote": "The interests are in the words of the report.", "rule": [T.curly(x) for x in RULE],
             "records": [{"label": "Registration on GitHub", "href": "https://github.com/thirdsystem-aias/aias/blob/v1.46-prereg-r1/osf/methodology/v1_46/prereg/PRE_REGISTRATION_v1_46.md", "note": "TO_FILL"},
                         {"label": "Paper, report and code on GitHub", "href": "TO_FILL", "note": "TO_FILL"}, {"label": "Data on OSF", "href": "https://osf.io/ec6wh/files/osfstorage", "note": "Folder methodology/v1_46"}],
             "models": V.MODELS,
             "source": "Source: Third System, AIAS\u2122 v1.46, pre-registration tag v1.46-prereg-r1, scored once. Registration, scripts and results: osf.io/ec6wh, folder methodology/v1_46. Report TS-BR-v1.46-r1, SHA-256 TO_FILL. Paper, SHA-256 TO_FILL."}},
         "Studies list": {"id": T.STUDY, "date": "TO_FILL", "type": "Method", "title": T.curly(C.TITLE[h]), "paperTitle": T.curly(PAPER), "topic": T.curly("Whether a brand's share of mentions moves less than its share of answers when the questions change"),
                          "paper": "TO_FILL", "paperPages": "TO_FILL", "report": "TO_FILL", "reportPages": 3 if res.rows else 2, "found": f(FOUND[h])}}
    T.site_limits(e)
    return e


def page(e, res):
    r, k = e["study-results.json"][T.STUDY], e["Studies list"]
    x = r["rows"][0]
    return "\n".join(["> " + e["note"], "", f"# {k['title']}", "", f"AIAS\u2122 {T.STUDY}. The paper: {k['paperTitle']}", "", "## In short", "", e["plain.json"][T.STUDY]["short"], "", f"## {r['tableTitle']}", "", r["tableIntro"], "", "| Test | Result |", "|---|---|",
                      f"| **{x['name']}** ({x['role'].lower()}). {x['bar']} | {x['value']}. **{x['verdict'].capitalize()}.** |", "", r["tableCaption"], "", "**More on this result.** " + r["gate"], "", f"## {r['ruleTitle']}", "", "\n\n".join(r["rule"]), "", r["source"]]) + "\n"


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
    a = a.parse_args()
    res = V.Result(a.data, a.released)
    e = entries(res)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "site_entries.json").write_text(json.dumps(e, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (a.out / "SITE_PAGE.md").write_text(page(e, res), encoding="utf-8")
    p = e["plain.json"][T.STUDY]
    print("site entry:", res.h, len(p["found"]), "characters,", len(p["short"].split()), "words")
