"""The report for brand managers (TS-BR-v0.85-r1) in words, for every ending of v0.85, written on December 25, 2026, before any answer of the study existed.
Managerial register, contractions, the employer never named. text(res) picks what fits the scorer's file. {{key}} is a value of values_v0_85.py. The sentences
fixed in section 6 of the registration come from the registration itself (res.reg), word for word."""

CODE = "TS-BR-v0.85-r1"
KICKER, KICKER_2, KICKER_3 = "BRIEF · ADVERTISING LINES IN AI ANSWERS", "WHAT WE FOUND AND WHAT IT MEANS", "EVERY LINE: WHAT THREE AI MODELS ANSWERED"
TITLE = {
    "C few": "AI links some brands with what their lines say. Your line may not be the reason",
    "C": "AI links brands with what their lines say. Your line may not be the reason",
    "F": "Asked for what your line says, AI brings you up under ten points more, if at all",
    "U": "Does your line work on AI? We can't tell yet",
    "X": "Does your line work on AI? This study can't say",
}
OPENING = "You've spent years teaching people your line. When a buyer asks an AI for what the line says, in other words, does your brand come up? We tested 77 US lines on three AI models. "
STAND = {
    "C few": OPENING + "On average the brands did come up more, though {{n_nogain}} of the 77 gained nothing. And the gain may only mean that AI knows what each brand sells.",
    "C": OPENING + "On average the brands did come up more, and that may only mean that AI knows what each brand sells.",
    "F": OPENING + "On average the gain is under ten points, if there's one at all.",
    "U": OPENING + "We can't say whether the gain reaches ten points, the bar we'd set.",
    "X": OPENING + "One of the models gave too few usable answers, so there's no result.",
}
NUMBERS = [("{{lift}}", "points", "Average gain in recommendations on a brand's own idea", "It could be {{lift_ci}}. Our bar was 10"),
           ("{{own}}", "", "Answers that recommend the brand on its own idea", "On rivals' ideas: {{other}}"),
           ("{{known}}", "of 77", "Lines whose brand the AIs give when they see the line itself", "In at least 90% of answers")]
NUMBERS_X = [("{{bad_pct}}", "", {"answers": "Questions that {{bad_model}} answered", "brands": "Answers of {{bad_model}} to buyers that name a brand"}, {"answers": "Our rule asks for 90%", "brands": "Our rule asks for 80%"}),
             ("{{n_answers}}", "", "Answers we got from the three models", "Of 1,704 questions sent"),
             ("77", "", "US advertising lines in the test", "In eight categories")]
NOTES = ["Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon, web search off, {{collected_on}}. One line a brand, in cars, fast food, car insurance, hotels, airlines, spirits, clothing brands and clothing stores. The lines come from a public ranking by the research firm Distinctive BAT, whose scores we don't print. Numbers are rounded, so a difference can be one point off.",
         "The rules were public before we asked: github.com/thirdsystem-aias/aias, tag v0.85-prereg-r1. This text was written for every possible result before the first answer, and a program filled in the numbers. Some wording was corrected before the score, without seeing an answer (log, Entry 3), and names and grammar after it. The first page then also got the number of lines that gained nothing (Entry 4)."]
MARKS = ("on three AI models.", {"C": "what each brand sells.", "F": "one at all.", "U": "the bar we'd set.", "X": "there's no result."})

MAIN = "**{0}** On average a brand gets {{{{own}}}} of the recommendations on its own idea. On the ideas of the other brands in its category it gets {{{{other}}}}. That's a {1} of {{{{lift}}}} points. It could be {{{{lift_ci}}}}, and our bar was 10."
WHY = {
    "C": "**Don't credit your line.** {0} An airline with low fares would come up for low fares even if nobody had written a slogan about them.",
    "F": "**A yes wouldn't have proved much either.** An AI that only knows what each brand sells would have passed this test without ever seeing a line.",
    "U": "**Even a yes would leave a doubt.** An AI that only knows what each brand sells would pass this test without ever seeing a line.",
}
BELOW = "**The brands even lost a little.** The whole range is below zero, so a brand came up somewhat less on its own idea than on the ideas of others."
AVERAGE = "**Lines differ.** The middle one gains {{median}}. Gains of 25 points or more: {{n25}} of the 77. No gain, or a loss: {{n_nogain}}."
FEW = " Fewer than half of the lines reach our bar."
LEAD = "**You or the leader?** {0} On the ideas of these {{{{n_no}}}} lines the owner gets {{{{no_own}}}} and the category's most named brand {{{{no_leader}}}}."
CLAIM = "**Facts or moods?** {0} The gain is {{{{yes}}}} points for claims that can be checked and {{{{mood}}}} for the rest."
CLAIM_C = " That's what we'd expect from an AI that knows what companies are like."
FAMOUS = "**Do better known lines do better?** {0}"
REVERSE = " If anything, they do worse here, and our fixed sentence has no words for that."
KNOWN = "**Knowing a line is a different job.** Shown the line itself, AI gives the right brand in at least 90% of answers for {{known}} of the 77 lines. Of those, {{n_known_low}} gain under ten points when a buyer asks for what they say."
KNOWN_ALL = "**What AI knows.** Shown the line itself, AI gives the right brand in at least 90% of answers for {{known}} of the 77 lines. None of those gains under ten points when a buyer asks for what it says."
KNOWN_0 = "**AI doesn't reliably know these lines.** It gives the right brand in at least 90% of answers for none of the 77."
ODD = "**The result leans on some categories.** It changes {{odd}}."
LOW = "**The models disagree.** {{low}} would be on the other side of our bar. The gain is {{by_model}}."

DO = {
    "C": ["Ask an AI for what your line says, in a buyer's words and without your name, and see who it recommends. Your row in the table is a start.",
          "Don't use this result to defend a line or its budget. It can't tell your advertising from what you sell.",
          "If a rival is named most on your idea, ask what AI could have read about that rival. That's a guess to check, and this study didn't look at reasons."],
    "F": ["Treat being known for your line and being recommended for what it says as two different jobs. The second needs other work.",
          "Look up your row in the table. It shows who is recommended on your idea, which is where a rival collects the credit.",
          "Don't drop a line because of this. A line does its work among people if it brings up your brand, whatever it says."],
    "U": ["Don't plan on either answer.",
          "Look up your row in the table as a description. It shows who was recommended on your idea in 12 answers at most, and that's a small number.",
          "If you want to know for your own line, ask in several wordings and on several models before you act."],
    "X": ["Don't plan on either answer. This study doesn't give one.",
          "You can still ask an AI for what your line says, in a buyer's words and without your name, and see who it recommends. One answer is an anecdote, so ask many times."],
}
LIMITS = ["An AI wrote the buyers' wishes, and it knows the lines and the brands. It may have leaned on what it knows. A second session of the same AI checked them.",
          "The three answers on leaders, facts and better known lines are side results. They're wrong more often than the main one, so treat them as leads.",
          "One row of the table rests on 12 answers at most. It describes them, and luck can move it.",
          "Three models, US English, no web search. The apps your buyers use may answer differently."]
WHAT_X = ["**There's no result.** {0} {{{{bad_model}}}} {1}",
          "**We don't read the rest.** Partial answers can favor the brands that a model likes to name. We fixed this rule before we asked anything. The figures from the answers that did arrive are public, and we draw nothing from them.",
          "**Even a yes would have left a doubt.** An AI that only knows what each brand sells would pass this test without ever seeing a line."]
BAD = {"answers": "answered {{bad_n}} of its {{bad_of}} questions, and our rule asks for at least 90%.", "brands": "gave a brand in {{bad_n}} of its {{bad_of}} answers to buyers, and our rule asks for at least 80%."}

TABLE_LEAD = "<b>A description, with no test in any row.</b> <i>Own</i> is how often the brand is recommended on its own line's idea, and <i>others</i> how often on the ideas of the other lines. <i>Known</i> is how often the AIs give the brand when they see the line itself. The last column has the brand named most on the idea. Shares are in percent. A star marks a brand outside our list. The table describes what AI models said and is no statement about any company or its products."
DISC = {
    "conflicts_of_interest": "The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some of those brands are in this study. No brand of the group itself is in it. The group has also invested in or works with makers of the AI models measured here. "
    "The author's employer had no role in this research. Third System began selling brand diagnostics in December 2026, and either answer could help sell advice on brand language.",
    "held_out_brands": "Lines that hold the brand's name or a category word are out, and so are lines that make no claim. That leaves out some of the best known ones. The registration lists all 135 lines we looked at, with the reasons.",
    "ai_use": "Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote the rules, the buyers' wishes, the code and this brief. One of the three models measured is also a Claude model. The author takes responsibility for the publication.",
    "independence": "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts.",
}


def text(res):
    h, reg = res.h, res.reg
    esc = lambda s: s.replace("{", "{{").replace("}", "}}")      # noqa: E731
    out = {"title": TITLE["C few" if h == "C" and res.few else h], "stand": STAND["C few" if h == "C" and res.few else h], "marks": (MARKS[0], MARKS[1][h]), "notes": NOTES, "disc": DISC}
    limits = ["\u2022 " + reg["LIMIT"], *("\u2022 " + x for x in (LIMITS if h != "X" else LIMITS[:1] + LIMITS[-1:]))]
    do = ["\u2022 " + x for x in DO[h]]
    if h == "X":
        out["numbers"] = [tuple(x[res.fault] if isinstance(x, dict) else x for x in n) for n in NUMBERS_X]
        first = WHAT_X[0].format(esc(reg["X"]), "\0").replace("\0", BAD[res.fault])
        out["found"], out["beside"] = [first, *WHAT_X[1:]], []
    else:
        out["numbers"] = NUMBERS
        main = MAIN.format(esc(reg[h]), "gain" if res.v["lift"][0] > 0 else "difference") + (" " + reg["SMALL"] if h == "F" and res.above else "")
        lead, claim, famous = (reg[k + ":" + res.v[k]] for k in ("leader", "checkable", "link"))
        out["found"] = [main, WHY[h].format(reg["PASS"]) if h == "C" else WHY[h], *([BELOW] if res.below else []), AVERAGE + (FEW if res.few else ""),
                        *([ODD] if res.odd else []), *([LOW] if res.low else []),
                        (KNOWN if int(res.val["n_known_low"]) else KNOWN_ALL) + (" " + reg["KNOWN"] if res.known else "") if int(res.val["known"]) else KNOWN_0]
        out["beside"] = [LEAD.format(esc(lead)), CLAIM.format(esc(claim)) + (CLAIM_C if h == "C" and res.v["checkable"] == "CHECKABLE CLAIMS LEAD MORE" else ""), FAMOUS.format(esc(famous)) + (REVERSE if res.reverse else "")]
    out["do"], out["limits"] = do, limits
    return out
