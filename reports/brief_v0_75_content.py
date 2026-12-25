#!/usr/bin/env python3
"""Text of the v0.75 report (TS-BR-v0.75-r1) for every outcome, written on December 23, 2026, before any answer of the study existed.
Managerial register: no hypothesis labels. Every number is a {{key}} of papers/v0_75/values_v0_75.py. C, M, F and U stand for confirmed,
marginal, falsified and undetermined. The employer is never named. text(res) picks the blocks; run as a script it writes REPORT.md.
Usage: brief_v0_75_content.py --data DIR --out DIR [--released]"""
import argparse
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "papers/v0_75"))
import texts_v0_75 as T  # noqa: E402
import values_v0_75 as V  # noqa: E402

CODE = "TS-BR-v0.75-r1"
KICKER = "BRIEF · HOW EXACT IS A BRAND'S AI SCORE?"
TITLE = {"C": "Your AI score can carry a margin. Here it is", "M": "Your AI score needs a wider margin", "F": "Your AI score depends on which questions are asked"}
STAND = "You're told that AI names your brand in 38% of answers. Would other questions have said 30%, or 50%? We asked three AI models 36 questions a category, three times each, and compared the answers with those to questions that somebody else had written. "
STAND_END = {"C": "The margin holds.", "M": "The margin is too narrow, so we've made it wider.", "F": "The margin doesn't hold, so we've made it wider."}
NUMBERS = [("{{m36}}", "Margin for a brand in half of the answers, with 36 questions"), ("{{m6}}", "The same with six questions, as most of our scores have today"), ("{{held}}", "Brands whose share stays inside our first margin when another author writes the questions. It should be 95%")]
MAIN = {
    "C": "**The margin works.** This was the main test, in beauty and spirits, and it's confirmed. For {{held}} of {{n_t}} brands, questions by two other authors gave a share inside our margin. We'd asked for at least 90%.",
    "M": "**The margin is too narrow.** This was the main test, in beauty and spirits, and it ended in between. For {{held}} of {{n_t}} brands, questions by two other authors gave a share inside our margin. We'd asked for at least 90%, and under 80% would have been a failure. So two to four times as many brands fall outside as a 95% margin allows.",
    "F": "**The margin fails when somebody else writes the questions.** This was the main test, in beauty and spirits. Only for {{held}} of {{n_t}} brands did questions by two other authors give a share inside our margin. We'd asked for at least 90%. So more than four times as many brands fall outside as a 95% margin allows.",
}
PRINT = {
    "C": "**What to print.** A brand in half of the answers gets {{m36}} with 36 questions and {{m6}} with six. Two brands near the middle are level unless they're more than {{mgap36}} points apart with 36 questions, or {{mgap6}} with six. All of this holds for other questions of this kind.",
    "M": "**What to print.** We'd fixed a rule for this case: the margin gets wider. A brand in half of the answers gets {{m36}} with 36 questions. With six questions, as most of our scores have today, it's {{m6}}. Two brands near the middle are level unless they're more than {{mgap36}} points apart with 36 questions, or {{mgap6}} with six.",
    "F": "**What to print.** We'd fixed a rule for this case: the margin gets wider. A brand in half of the answers gets {{m36}} with 36 questions. With six questions, as most of our scores have today, it's {{m6}}. Two brands near the middle are level unless they're more than {{mgap36}} points apart with 36 questions, or {{mgap6}} with six.",
}
SIX = {
    "C": "**In hotels and car insurance we found no clear problem with our own six questions.** They rank brands about as well as six picked at random from the larger set. We expected that from older answers. With {{n_y}} brands, a modest loss could go unseen.",
    "M": "**Our own six questions stay open in hotels and car insurance.** They may rank brands a little worse than six picked at random. We can't tell with {{n_y}} brands.",
    "F": "**Our own six questions rank brands in their own way in hotels and car insurance.** Six picked at random do better. We didn't expect that.",
    "U": "**We can't say how our own six questions do in hotels and car insurance.** Too many answers were missing there.",
}
SPIRITS = {
    "misfit": "In premium spirits our six give a ranking of their own. They ask about critics, competitions and hidden gems.",
    "open": "In premium spirits the doubt from older answers stays.",
    "fits": "In premium spirits our six gave a ranking of their own in older answers, and this time they didn't. We'll keep a caution there until we've asked again.",
    "out": "In premium spirits we couldn't look again, so the doubt from older answers stays.",
}
ORDER = {
    "C": "**Six questions can rank a category.** The ranking would match one from six other questions of the same kind at {{rel6}} out of 1 (95% interval {{rel6_lo}} to {{rel6_hi}}). That's about the order. It doesn't make the numbers exact.",
    "M": "**Six questions may be too few to rank a category.** The ranking would match one from six other questions of the same kind at {{rel6}} out of 1 (95% interval {{rel6_lo}} to {{rel6_hi}}).",
    "F": "**Six questions are too few to rank a category.** The ranking would match one from six other questions of the same kind at only {{rel6}} out of 1 (95% interval {{rel6_lo}} to {{rel6_hi}}).",
}
ORDER_NOTE = {"C": "", "M": " Another kind of question may rank them differently.", "F": " Another kind of question may rank them differently."}
ONE_AUTHOR = " The wider margin speaks of the average over many sets of questions. One other set can still land outside it more often than one time in twenty. We worked it out from these same answers, so it still needs a test of its own."
CHANGE = "**Your own trend is sharper than a comparison with a rival.** If the same six questions are asked again within days, a move of more than {{change6}} points is unlikely to be chance. We haven't tested that over months, when the models change too."
EARLIER = {
    "C": "**Our earlier scores stay as they are.** They were printed without this margin, so read close brands with care.",
    "M": "**Our earlier scores stay as they are.** They were printed without this margin, so treat small gaps between brands in them as level.",
    "F": "**Our earlier scores stay as they are.** They were printed without this margin, so treat small gaps between brands in them as level.",
}
DO = {
    "C": ["Ask for the margin beside every AI score. If there's none, ask how many questions are behind it.", "Treat two brands inside the gap as level, whatever the table says.", "To make a score sharper, add questions. Asking the same ones more often helps less."],
    "M": ["Ask for the margin beside every AI score, and ask who wrote the questions.", "Treat two brands inside the gap as level, whatever the table says.", "Ask to see the questions. They're part of the number."],
    "F": ["Ask to see the questions before you ask about the score, and ask who wrote them.", "Treat two brands inside the gap as level, whatever the table says.", "More questions of the same kind won't close this gap. Ask for questions from another source as well."],
}
NOT_MORE = "To make a score sharper, add questions. Asking the same ones more often helps less."
CANT = ["It can't say that real buyers ask these questions. AI models wrote all of them.", "It can't say why brands keep their shares. We didn't measure fame. In made-up runs, an AI that goes by fame alone passed these three tests nearly every time.", "It can't say that a score predicts sales, or how it will move next month.", "It covers three AI models, five categories and US English, with web search off. No person read the answers: rules found the names."]
CANT_WHY = "It can't say why other questions gave other shares. It could be who wrote them, what they ask about, or the {{days_since}} between the two sets."
WHERE = "The extra width was worked out in skincare, makeup and spirits, and we use it in hotels and car insurance too. In a smaller check there, our first margin held for {{held_services}} of {{n_services}} brands."
NOTES = ["36 questions a category, drawn by a rule from a grid of needs, occasions, budgets, buyers and wordings, with our own six beside them. 113 brands. {{n_answers}} answers, {{collected_on}}.", "The rules were public before we asked: github.com/thirdsystem-aias/aias, tag v0.75-prereg-r1. The paper has every brand with its margin."]
DISCLOSURE = ("**Interests.** The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some may be in this study. The group has also invested in or works with makers of the AI models measured here. "
              "The author's employer had no role in this research. Third System sells brand diagnostics, and a score with a known margin is easier to sell.\n\n"
              "**What we left out.** Headphones, because the corporate group that employs the author sells them. Cars, because most makes on our list have a business tie with that group. Two car insurers that no longer sell new car policies under those names.\n\n"
              "**AI use.** Anthropic's Claude (Claude Opus 5.6) proposed the study, wrote the code and drafted this brief before any answer was read. One of the three models tested is also a Claude model. No person checked the code. {{author_read}}\n\n"
              "**Independence.** Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts.")
SILENT = "One caution: 5% or more of the answers of {{silent_who}} named none of our brands."
FRAGILE = "On some parts of the data the main result would read differently ({{parts_other}}), so don't lean on the exact figure."
SEEDY = "The answer on our own six questions depends on a random draw: only {{seeds}} of 200 draws give it."
SPELL_MOVES = "Our reader misses NARS and Rhode when an answer writes them in other capitals. That's {{spell_n}} answers, and counting them would change at least one of the three results. We keep the registered one."
LEFT = "One gap: {{left_out}} dropped out, because too many answers were missing."


def text(res):
    t, y, s = T.letters(res)
    do = DO[t] if s == "C" else [*DO[t], "Don't accept a ranking from six questions." + (" Ask for at least {{need}}." if s == "F" and res.enough else " Ask for at least 12." if s == "M" else "")]
    hold = [x for x, on in ((SILENT, res.silent), (FRAGILE, res.fragile), (LEFT, res.left_out), (SEEDY, res.seedy), (SPELL_MOVES, res.spell == "moves")) if on]
    return {"title": TITLE[t], "standfirst": STAND + STAND_END[t], "numbers": NUMBERS,
            "sections": [("What we found", [MAIN[t], PRINT[t] + ("" if t == "C" else ONE_AUTHOR), SIX[y] + " " + SPIRITS[res.spirits], ORDER[s] + ORDER_NOTE[t], CHANGE, EARLIER[t]]), *([("What to keep in mind", hold)] if hold else []), ("What to do", do), ("What it can't show", CANT if t == "C" else [CANT_WHY, *([WHERE] if res.services else []), *CANT])]}


def report(res):
    X = text(res)
    L = (["> MADE-UP TEST. NOTHING HERE IS A RESULT.", ""] if res.madeup else []) + ["> DRAFT, held back until the paper and the full table are public.", "", KICKER, "", "# " + X["title"], "", X["standfirst"], "", "| Number | What it is |", "|---|---|"] + [f"| **{a}** | {b} |" for a, b in X["numbers"]]
    for h, ps in X["sections"]:
        L += ["", "## " + h, ""] + (["\n".join("- " + p for p in ps)] if h.startswith("What to do") or h.startswith("What it") else ["\n\n".join(ps)])
    L += ["", "## The three tests", "", "| What we tested | Result | Our rule |", "|---|---|---|",
          "| Does the margin hold when somebody else writes the questions? (main test) | {{inside}} of {{n_t}} brands ({{held}}): **{{v1}}** | Yes from 90%. No under 80% |",
          "| Do our six questions rank hotels and car insurers like six picked at random? | " + ("a loss of {{loss}}, P {{p}}: **{{v2}}**" if res.typical else "**{{v2}}**") + " | Yes if the loss is 0.05 or less and P is 0.10 or more. No if it's above 0.05 and P is under 0.025 |",
          "| Do six questions rank a category reliably? | {{rel6}} ({{rel6_lo}} to {{rel6_hi}}): **{{v3}}** | Yes from 0.70, if the lower end is above 0.50. No if the upper end is under 0.70 |", "",
          "We expected yes on the second and third from older answers. On the first, older answers pointed to a miss.", "", *(x + "\n" for x in NOTES), DISCLOSURE, "", f"{CODE} · AIAS™ v0.75"]
    out = V.fill("\n".join(L), res)[0]
    assert "Samsung" not in out and "{{" not in out
    return out + "\n"


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--data", required=True), a.add_argument("--out", type=Path, required=True), a.add_argument("--released", action="store_true")
    a = a.parse_args()
    r = V.Result(a.data, a.released)
    if r.short:
        sys.exit("The study gives no result by its own rule: no report is written")
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "REPORT.md").write_text(report(r), encoding="utf-8")
