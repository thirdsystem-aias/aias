#!/usr/bin/env python3
"""The site entry of v0.85 for every ending, written on December 25, 2026, before any answer of the study existed: site_entries.json and SITE_PAGE.md, for a site branch to
copy after the author's yes. Third System speaks as we, and the employer is never named. Numbers come from papers/v0_85/values_v0_85.py, the fixed sentences from the
registration. Usage: site_v0_85.py --data DIR --out DIR [--released]"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "papers/v0_85"))
import values_v0_85 as V  # noqa: E402

PAPER = "Does a Brand's Line Work on AI? A Pre-Registered Test of 77 US Advertising Lines"
TITLE = {"C few": "AI links some brands with what their lines say. The line may not be the reason",
         "C": "AI links brands with what their lines say. The line may not be the reason", "F": "Asked for what a brand's line says, AI brings the brand up under ten points more, if at all",
         "U": "Does a brand's line work on AI? We can't tell yet", "X": "Does a brand's line work on AI? This study can't say"}
FOUND = {"C few": "Asked for what a brand's line says, AI names the brand {{lift}} points more often on average, but {{n_nogain}} of 77 gain nothing. AI may just know what they sell.",
         "C": "Asked for what a brand's line says, AI names the brand {{lift}} points more often on average. That may only mean that AI knows what the brand sells.",
         "F": "Asked for what a brand's line says, AI names the brand under ten points more often, if anything: {{lift}} ({{lift_ci}}).",
         "U": "We can't tell yet whether the idea of a brand's line leads AI to the brand. The gain is {{lift}} points ({{lift_ci}}), and our bar was 10.",
         "X": "No result: one of the three AI models gave too few usable answers, so we can't say whether a brand's line works on AI."}
OPEN = "We took 77 US advertising lines and had each one said again in other words, as something a buyer wants. Then we asked three AI models which brand to choose, with the rules fixed beforehand. "
MID = {"C": "A brand got {{own}} of the recommendations on its own idea and {{other}} on the ideas of the other brands in its category. That gain of {{lift}} points could be {{lift_ci}}, and our bar was 10, so the test is confirmed. ",
       "F": "A brand got {{own}} of the recommendations on its own idea and {{other}} on the ideas of the other brands in its category. That gain of {{lift}} points could be {{lift_ci}}, all of it under our bar of 10, so the test is falsified. ",
       "U": "A brand got {{own}} of the recommendations on its own idea and {{other}} on the ideas of the other brands in its category. That gain of {{lift}} points could be {{lift_ci}}, and our bar was 10, so the result is undetermined. ",
       "X": "{{bad_model}} gave too few usable answers. By a rule we'd fixed beforehand there's no result, and we draw nothing from the answers that did arrive. "}
WHY = {"C": "Don't credit the line for it: an AI that has never seen the line, and only knows what the brand sells or is known for, would pass this test too. ",
       "F": "Even a yes wouldn't have shown that the line did the work, because an AI that only knows what each brand sells would pass this test too. ",
       "U": "Even a yes would leave a doubt, because an AI that only knows what each brand sells would pass this test too. ",
       "X": "Even a yes would have left a doubt, because an AI that only knows what each brand sells would pass this test too. "}
KNOWN = "Shown the line itself, AI gives the right brand in at least 90% of answers for {{known}} of the 77 lines. "
JOB = "Of those, {{n_known_low}} gain under ten points when a buyer asks for what they say. "
LAST = "The lines come from a public ranking of slogans by another firm, and we print none of its scores. Nothing here shows that advertising a line taught an AI anything, that a line changes what people buy, or that a brand should change its line."
BAR = "Holds if the gain is ten points or more and the whole interval is above zero. Fails if the whole interval is under ten points."
RULE = ["The author takes responsibility for the publication.",
        "The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some of those brands are in this study. No brand of the group itself is in it. "
        "The group has also invested in or works with makers of the AI models measured here. The author's employer had no role in this research. Third System began selling brand diagnostics in December 2026, and either answer could help sell advice on brand language.",
        "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts."]
IND = ["Cars", "Fast food", "Car insurance", "Hotels", "Airlines", "Spirits", "Clothing and department stores"]
curly = lambda s: re.sub(r'"([^"]*)"', "\u201c\\1\u201d", s).replace("'", "\u2019")      # noqa: E731


def entries(res):
    few = res.h == "C" and res.few
    h, reg, f = res.h, res.reg, lambda s: curly(V.fill(s, res)[0].strip())      # noqa: E731
    short = f(OPEN + (MID[h] + ("The average hides a split: {{n_nogain}} of the 77 lines gain nothing. " if few else "") if h == "X" or res.v["lift"][0] > 0 else MID[h].replace("That gain", "That difference")) + (reg["SMALL"] + " " if h == "F" and res.above else "") + WHY[h] + ("" if h == "X" else KNOWN + (JOB if int(res.val["n_known_low"]) else "")) + LAST)
    if h == "X":
        value, gate = f({"answers": "{{bad_model}} answered {{bad_pct}} of its questions, and the rule asks for 90%", "brands": "{{bad_model}} gave a brand in {{bad_pct}} of its answers to buyers, and the rule asks for 80%"}[res.fault]), curly(reg["X"] + " " + reg["LIMIT"])
    else:
        value = f(("A gain" if res.v["lift"][0] > 0 else "A difference") + " of {{lift}} points (95% interval {{lift_ci}})")
        fixed = reg[h] + (" " + reg["PASS"] if h == "C" else " " + reg["SMALL"] if h == "F" and res.above else "")
        gate = " ".join([curly(fixed), *(curly(reg[k + ":" + res.v[k]]) for k in ("leader", "checkable", "link")), *([f("On that last one the whole interval is below zero, so if anything better known lines lead less.")] if res.reverse else []),
                         *([curly(reg["KNOWN"])] if res.known else []), f("These side readings are wrong more often than the main test, so they're leads for another study. The middle line gains {{median}}. Gains of 25 points or more: {{n25}} of the 77."),
                         *([f("The result changes {{odd}}.")] if res.odd else []), *([f("{{low}} would be on the other side of our bar.")] if res.low else []), curly(reg["LIMIT"])])
    e = {"note": ("MADE-UP TEST. NOTHING HERE IS A RESULT. " if res.madeup else "") + "DRAFT, not yet approved by the author. Copy into a site branch only after his yes. Every TO_FILL is open.",
         "plain.json": {"v0.85": {"found": f(FOUND["C few" if few else h]), "short": short, "ind": IND}},
         "study-results.json": {"v0.85": {
             "tableTitle": "One test", "columns": ["Test", "Result and verdict"], "tableIntro": curly("The lines, the buyers' wishes, the questions and the scorer were public before the first answer. The text for every possible result was written before it too. Some wording was corrected before the score, without seeing an answer (log, Entry 3), and names and grammar after it. The summary then also got the number of lines that gain nothing (Entry 4). Numbers are rounded, so a difference can be one point off."),
             "rows": [{"id": "1", "name": curly("The idea of a brand's line leads an AI to the brand"), "role": "Main test", "value": value, "bar": BAR, "verdict": "UNDETERMINED" if h == "X" else res.v["label"],
                       "ask": curly("Asked for what a line says, in other words, does an AI name the brand more often than when asked for another brand's line?"), "note": ""}],
             "gate": gate, "tableCaption": curly("\"I'm looking for a car. I'd like one that is unmatched from behind the wheel. Which brand should I choose? Reply with one brand name only.\" One of 568 questions to each of three models, web search off, ") + f("{{collected_on}}."),
             "ruleTitle": curly("The author's statement and interests"), "ruleNote": "The interests are in the words of the report.", "rule": [curly(x) for x in RULE],
             "records": [{"label": "Registration on GitHub", "href": "https://github.com/thirdsystem-aias/aias/blob/v0.85-prereg-r1/osf/v85/prereg/PRE_REGISTRATION_v0_85.md", "note": "25 December 2026"},
                         {"label": "Paper, report and code on GitHub", "href": "TO_FILL", "note": "TO_FILL"}, {"label": "Data on OSF", "href": "https://osf.io/ec6wh/files/osfstorage", "note": "Folder v85"}],
             "models": list(V.MODELS.values()),
             "source": "Source: Third System, AIAS\u2122 v0.85, pre-registration tag v0.85-prereg-r1, scored once. Registration, questions, answers and results: osf.io/ec6wh, folder v85. Report TS-BR-v0.85-r1, SHA-256 TO_FILL. Paper, SHA-256 TO_FILL."}},
         "Studies list": {"id": "v0.85", "date": "TO_FILL", "type": "Validity", "title": curly(TITLE["C few" if h == "C" and res.few else h]), "paperTitle": curly(PAPER), "topic": curly("Whether the idea of a brand's advertising line leads an AI to recommend the brand"),
                          "paper": "TO_FILL", "paperPages": "TO_FILL", "report": "TO_FILL", "reportPages": 2 if h == "X" else 4, "found": f(FOUND["C few" if few else h])}}
    check(e)
    return e


def check(e):
    """The limits of the site's own tests (tests/unit/plain.test.ts)."""
    p = e["plain.json"]["v0.85"]
    s = re.split(r"(?<=[.?!])\s+(?=[A-Z])", p["short"])
    n = len(p["short"].split()), max(len(x.split()) for x in s)
    if not (60 < len(p["found"]) <= 160 and 2 <= len(s) <= 11 and n[0] <= 258 and n[1] <= 45):
        V.stop(f"the site's limits: found {len(p['found'])}, sentences {len(s)}, words {n[0]}, longest {n[1]}")
    if re.search("['\"]", p["found"] + p["short"]) or re.search("Samsung|Harman|Cheil|\\{\\{", json.dumps(e)):
        V.stop("a straight quote, an open number or the employer's name")


def page(e, res):
    r, l = e["study-results.json"]["v0.85"], e["Studies list"]
    x = r["rows"][0]
    return "\n".join(["> " + e["note"], "", f"# {l['title']}", "", f"AIAS\u2122 v0.85. The paper: {l['paperTitle']}", "", "## In short", "", e["plain.json"]["v0.85"]["short"], "", f"## {r['tableTitle']}", "", r["tableIntro"], "", "| Test | Result |", "|---|---|",
                      f"| **{x['name']}** ({x['role'].lower()}). {x['bar']} | {x['value']}. **{x['verdict'].capitalize()}.** |", "", "**More on this result.** " + r["gate"], "", f"## {r['ruleTitle']}", "", "\n\n".join(r["rule"]), "", r["source"]]) + "\n"


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--data", type=Path, required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
    a = a.parse_args()
    res = V.Result(a.data, a.released)
    e = entries(res)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "site_entries.json").write_text(json.dumps(e, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (a.out / "SITE_PAGE.md").write_text(page(e, res), encoding="utf-8")
    print("site entry:", res.h, len(e["plain.json"]["v0.85"]["found"]), "characters,", len(e["plain.json"]["v0.85"]["short"].split()), "words")
