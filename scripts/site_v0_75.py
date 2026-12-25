#!/usr/bin/env python3
"""Site text of v0.75 for every outcome, written on December 23, 2026, before any answer of the study existed: a page draft (SITE_PAGE.md)
and the entries that the site needs (site_entries.json). First person, as on the site. The employer is never named. Every number is a
{{key}} of papers/v0_75/values_v0_75.py. It writes outside any site branch. Usage: site_v0_75.py --data DIR --out DIR [--released]"""
import argparse
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "papers/v0_75"))
import texts_v0_75 as T  # noqa: E402
import values_v0_75 as V  # noqa: E402

PLAIN = {"C": "An AI score can carry a margin, and here it is", "M": "An AI score needs a wider margin", "F": "An AI score depends on which questions are asked"}
TITLE = "How Far Would a Brand's AI Score Move with Other Questions? A Pre-Registered Test of a Printed Margin of Error"
TOPIC = "How exact a brand's share of AI answers is, and what margin to print beside it"
LINE1 = {
    "C": "I asked three AI models 36 questions a category to see how far a brand's share of answers depends on the questions. The margin I'd worked out held for {{held}} of brands when other authors wrote the questions.",
    "M": "I asked three AI models 36 questions a category to see how far a brand's share of answers depends on the questions. The margin I'd worked out held for {{held}} of brands when other authors wrote the questions. It should be 95%, so I've widened it.",
    "F": "I asked three AI models 36 questions a category to see how far a brand's share of answers depends on the questions. The margin I'd worked out held for only {{held}} of brands when other authors wrote the questions. It should be 95%, so I've widened it.",
}
LINE2 = {
    "C": "With six questions, treat two brands near the middle as level unless they're more than {{mgap6}} points apart.",
    "M": "Ask to see the questions behind a score, and treat two brands near the middle as level unless they're more than {{mgap6}} points apart with six questions.",
    "F": "Ask to see the questions behind a score, and treat two brands near the middle as level unless they're more than {{mgap6}} points apart with six questions.",
}
FOUND = {
    "C": "The margin for an AI score held for {{held}} of brands with other authors' questions. With six questions, a gap of {{mgap6}} points can still be chance.",
    "M": "My margin for an AI score held for {{held}} of brands with other authors' questions. It should be 95%, so I've widened it.",
    "F": "My margin for an AI score failed. It held for only {{held}} of brands with other authors' questions. It should be 95%, so I've widened it.",
}
OPEN = ("Three AI models answered 36 questions a category, picked by a rule and a random draw, and my own six. "
        "In skincare, makeup and premium spirits I set the answers beside those to 28 questions a category by two other authors, also AI models. ")
MID = {
    "C": "The margin held for {{held}} of {{n_t}} brands, and I'd asked for at least 90%, so the main test is confirmed. For other questions of this kind, a brand in half of the answers gets {{m36}} with 36 questions and {{m6}} with six. ",
    "M": "The margin held for {{held}} of {{n_t}} brands: I'd asked for at least 90%, and under 80% is a failure, so the main test is marginal. By a rule fixed beforehand the margin gets wider: a brand in half of the answers now gets {{m36}} with 36 questions and {{m6}} with six. I worked that out from these same answers, so it still needs its own test, and one other set can land outside it more often than one time in twenty. ",
    "F": "The margin held for only {{held}} of {{n_t}} brands, where 95% should fit and under 80% counts as a failure, so the main test failed. By a rule fixed beforehand the margin gets wider: a brand in half of the answers now gets {{m36}} with 36 questions and {{m6}} with six. I worked that out from these same answers, so it still needs its own test, and one other set can land outside it more often than one time in twenty. ",
}
WHY = "The cause could be who wrote the questions, what they ask about, or the {{days_since}} between the sets. "
SIX = {
    "C": "I found no clear loss from my own six questions in hotels and car insurance, ",
    "M": "It's open whether my own six rank hotels and car insurers as well as a random six, ",
    "F": "My own six rank hotels and car insurers less well than a random six, which I didn't expect, ",
    "U": "Too many answers were missing to judge my own six in hotels and car insurance, ",
}
SPIRITS = {"misfit": "and in premium spirits they rank brands in a way of their own. ", "open": "and in premium spirits I still have a doubt about them. ", "fits": "and in premium spirits they did fine here, unlike in older answers. ", "out": "and in premium spirits I still have a doubt about them. "}
ORDER = {
    "C": "Six questions rank a category reliably against others of the same kind ({{rel6}} out of 1). ",
    "M": "Whether six questions are enough to rank a category stays open ({{rel6}} out of 1). ",
    "F": "Six questions are too few to rank a category reliably ({{rel6}} out of 1). ",
}
LAST = "I didn't measure fame: in made-up runs an AI that knows only fame passed these tests nearly every time. Nothing here shows that real buyers ask these questions, or that a score matters to sales."
NOT_LISTED = "The table covers 113 brands on lists I'd fixed before. If yours isn't there, nobody looked for it. A brand that six questions never bring up could still be in up to {{zero6}} of answers."


def entries(res):
    t, y, s = T.letters(res)
    f = lambda x: V.fill(x, res)[0].strip()      # noqa: E731
    care = [x for x, on in ((f"5% or more of the answers of {res.val['silent_who']} named none of my brands", res.silent), (f"{res.val['left_out']} dropped out for missing answers", res.left_out),
                            ("on some parts of the data the main result would read differently", res.fragile), (f"only {res.val['seeds']} of 200 random draws give the answer on my own six", res.seedy),
                            (f"counting NARS and Rhode in other capitals ({res.val['spell_n']} answers) would change at least one result", res.spell == "moves")) if on]
    hold = "Caution: " + "; ".join(care) + ". " if care else ""
    curly = lambda x: x.replace("'", "\u2019")      # noqa: E731
    short = curly(f(OPEN + MID[t] + ("" if t == "C" else WHY) + SIX[y] + SPIRITS[res.spirits] + ORDER[s] + hold + LAST))
    two, line = [f(LINE1[t]), f(LINE2[t])], curly(f(FOUND[t]))
    rows = [{"id": "1", "name": "The margin holds when somebody else writes the questions", "role": "Main test", "value": f("{{inside}} of {{n_t}} brands inside the margin ({{held}})"), "bar": "Holds from 90%. Fails under 80%.", "verdict": res.h["H_Transfer"]},
            {"id": "2", "name": "My six questions are typical in hotels and car insurance", "role": "Second test, expected to hold", "value": f("A loss of {{loss}} in rank agreement, P {{p}}") if res.typical else "No figure", "bar": "Holds if the loss is 0.05 or less and P is 0.10 or more. Fails if the loss is above 0.05 and P is under 0.025.", "verdict": res.h["H_Typical"]},
            {"id": "3", "name": "Six questions rank a category reliably", "role": "Second test, expected to hold", "value": f("{{rel6}} (95% interval {{rel6_lo}} to {{rel6_hi}})"), "bar": "Holds from 0.70, if the lower end is above 0.50. Fails if the upper end is under 0.70.", "verdict": res.h["H_Six"]}]
    return {"note": "DRAFT. Copy into a site branch only after the paper and the full table are public. Every TO_FILL is open.", "made_up": res.madeup, "outcome": res.h, "plain.json": {"v0.75": {"found": line, "short": short, "ind": ["Skincare", "Cosmetics", "Spirits", "Hotels", "Car insurance"]}},
            "study-results.json": {"v0.75": {"tableTitle": "Three tests", "columns": ["Test", "Result and verdict"], "tableIntro": "The questions, the brands and the rules were public before the first question. Older answers had made the second and third results likely. On the first, older answers pointed to a miss.", "rows": [{**r, "verdict": r["verdict"].capitalize(), "ask": "", "note": ""} for r in rows],
                                             "source": "Source: Third System, AIAS™ v0.75, pre-registration tag v0.75-prereg-r1, scored once. Registration: osf.io/ec6wh, v75. Answers and result: TO_FILL."}},
            "Studies list": {"id": "v0.75", "type": "Reliability", "title": PLAIN[t], "paperTitle": TITLE, "topic": TOPIC, "paper": "TO_FILL", "brief": "TO_FILL", "found": line}}, two


def page(e, two, res):
    r = e["study-results.json"]["v0.75"]
    L = (["> MADE-UP TEST. NOTHING HERE IS A RESULT.", ""] if res.madeup else []) + ["> DRAFT, held back until the paper and the full table are public.", "", f"# {PLAIN[T.letters(res)[0]]}", "", f"AIAS™ v0.75. The paper: {TITLE}", "", "**Two-line summary for managers**", "", *(f"{x}  " for x in two), "", "## In short", "", e["plain.json"]["v0.75"]["short"], "",
         "## The margin to read beside a share", "", "| Questions behind the share | A brand in half of the answers | Two brands are level up to |", "|---|---|---|"]
    L += [V.fill(f"| {q} | {{{{m{q}}}}} | {{{{mgap{q}}}}} points |", res)[0] for q in (6, 12, 24, 36)]
    L += ["", f"## {r['tableTitle']}", "", r["tableIntro"], "", "| Test | Result |", "|---|---|"] + [f"| **{x['name']}** ({x['role'].lower()}). {x['bar']} | {x['value']}. **{x['verdict'].capitalize()}.** |" for x in r["rows"]]
    out = "\n".join(L + ["", r["source"], "", "## If your brand isn't in the table", "", V.fill(NOT_LISTED, res)[0], "", "The author's interests are in the paper's Declarations. Third System sells brand diagnostics that could use this table."]) + "\n"
    assert "Samsung" not in out + json.dumps(e) and "{{" not in out
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--data", required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
    a = a.parse_args()
    res = V.Result(a.data, a.released)
    a.out.mkdir(parents=True, exist_ok=True)
    if res.short:
        why = V.fill(T.SHORT_WHY[res.why], res)[0]
        (a.out / "SITE_PAGE.md").write_text(f"> DRAFT.\n\n# How far does an AI score move with other questions? No result this time\n\nAIAS™ v0.75\n\nThis study gives no result. {why[0].upper() + why[1:]}, and my own rule says that I can't bring in another model or fill the gap. The answers that did arrive are public.\n", encoding="utf-8")
        sys.exit(0)
    e, two = entries(res)
    (a.out / "SITE_PAGE.md").write_text(page(e, two, res), encoding="utf-8")
    (a.out / "site_entries.json").write_text(json.dumps(e, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
