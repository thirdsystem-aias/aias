#!/usr/bin/env python3
"""The sentences of the v1.44 paper, report and site page for every registered outcome, written on December 24, 2026, before any answer existed.
Every number is a {{key}} of values_v1_44.py. For the first test: C confirmed; R undetermined, only the curve check fails; D undetermined, the
date can't be ruled out; F falsified; U undetermined otherwise. For the other two: C, F, U."""

# ------------------------------------------------------------------ paper (third person, no version labels in the running text)
A_SAME = {
    "C": "The two jumps correlate at {{r}} (95% interval {{r_lo}} to {{r_hi}}) over {{n}} brands, and every registered check is met. The primary test is confirmed: jumps repeat on other questions. This does not show that a jump is the brand's own, because fame measured elsewhere, or price, would give the same result.",
    "R": "Jumps repeat, and fame may be why. Over {{n}} brands the two jumps correlate at {{r}} (95% interval {{r_lo}} to {{r_hi}}), but one registered check fails: the correlation falls to {{curve}} once a curve in the older rate is taken out. The primary test is therefore undetermined.",
    "F": "The jumps do not repeat. Over {{n}} brands the two correlate at only {{r}} (95% interval {{r_lo}} to {{r_hi}}). Asked again on the day, the six questions agree with their earlier answers at {{day}}, so the date does not explain the difference. The primary test is falsified.",
    "D": "The jumps do not match. Over {{n}} brands the two correlate at only {{r}} (95% interval {{r_lo}} to {{r_hi}}). {{B:DAY_A}} This leaves the date as a possible cause, and the primary test is undetermined.",
    "U": "The answer is open. Over {{n}} brands the two jumps correlate at {{r}} (95% interval {{r_lo}} to {{r_hi}}). The primary test is undetermined, and no claim follows from it. As a description, of the {{big_n}} brands that moved ten points or more on the six questions, {{big_same}} moved the same way on the 24, and {{big_ten}} by ten points or more.",
}
A_BRIDGE = {
    "C": "With 24 questions behind them, the jumps are ordered with a reliability of {{rel}} ({{rel_lo}} to {{rel_hi}}), and the second test is confirmed.",
    "F": "With 24 questions behind them, the jumps are ordered with a reliability of only {{rel}} ({{rel_lo}} to {{rel_hi}}), and the second test is falsified.",
    "U": "With 24 questions behind them, the jumps are ordered with a reliability of {{rel}} ({{rel_lo}} to {{rel_hi}}), and the second test is undetermined.",
}
A_GAIN = {"C": "Adding a brand's own jump on the six questions to its older rate {{B:GAIN_SAY}} (95% interval {{gain_lo}} to {{gain_hi}} smaller), and the third test is confirmed.",
          "F": "The third test is falsified: adding a brand's own jump on the six questions to its older rate {{B:GAIN_SAY}}.",
          "U": "The third test is undetermined: adding a brand's own jump on the six questions to its older rate {{B:GAIN_SAY}}."}
GAIN_SAY = {False: "makes the average miss {{gain}} smaller than adding the category's mean jump does", True: "makes the average miss {{gain_size}} larger than adding the category's mean jump does", None: "gives no figure that can be computed"}
GAIN_T = {False: "The average miss is {{gain_size}} smaller than with the category's average jump (95% interval of the gain {{gain_lo}} to {{gain_hi}})",
          True: "The average miss is {{gain_size}} larger than with the category's average jump (95% interval of the gain {{gain_lo}} to {{gain_hi}})", None: "No figure can be computed"}
A_USE = {
    "C": "The order of the jumps can be carried to other questions of this kind. The jump of a single brand cannot be read as exact.",
    "R": "The order of the jumps can be carried to other questions of this kind, whatever its cause.",
    "F": "Whoever prints a jump should name the questions it was measured on.",
    "D": "Until the point is settled, a jump should be printed for the questions it was measured on.",
    "U": "Until the point is settled, a jump should be printed for the questions it was measured on.",
}
DAY_A = {True: "Asked again on the day, the six questions agree with their earlier answers at {{day}}, below the registered 0.70.", False: "Too few of the six questions were answered by every model on the day to compare them with the earlier ones."}
R_SAME = {
    "C": "**The jumps repeat on the other questions.** The correlation is **{{r}}** (95% interval {{r_lo}} to {{r_hi}}). It stays between {{cut_lo}} and {{cut_hi}} when a category or a vendor is left out, and it is {{curve}} after the curve is taken out. The size check stands at {{size}}. All conditions are met, and the primary test is confirmed.",
    "R": "**The jumps repeat on the other questions, and the older rate alone may explain them.** The correlation is **{{r}}** (95% interval {{r_lo}} to {{r_hi}}). It stays between {{cut_lo}} and {{cut_hi}} when a category or a vendor is left out. After the curve in the older rate is taken out it is {{curve}}, below the 0.50 that the rule asks for. That is the only condition that fails. The registered label is undetermined, with this note, which was fixed before the first call.",
    "F": "**The jumps do not repeat on the other questions.** The correlation is **{{r}}** (95% interval {{r_lo}} to {{r_hi}}), below the 0.30 of the rule, and the interval stays under 0.50. The six questions asked again on the day agree with those of December 23 at {{day}}, where the rule asks for 0.70. The date is therefore no explanation, and the primary test is falsified.",
    "D": "**The jumps do not agree, and the date cannot be ruled out.** The correlation is **{{r}}** (95% interval {{r_lo}} to {{r_hi}}), low enough for the test to fail. {{B:DAY_R}} The registered label is undetermined, with this note, which was fixed before the first call.",
    "U": "**The primary test gives no verdict.** The correlation is **{{r}}** (95% interval {{r_lo}} to {{r_hi}}). It is undetermined because {{why}}. None of the eight checks in the table below reaches 0.50 either.",
}
DAY_R = {True: "The rule also asks that the six questions asked again on the day agree with those of December 23 at 0.70 or more, and they agree at {{day}}.", False: "The rule also asks for a comparison between the six questions of December 23 and the same six on the day, and in at least one category fewer than five of them were answered by every model."}
R_BRIDGE = {
    "C": "**24 questions are enough to order the jumps.** Another set of 24 from the same grid would order them alike at **{{rel}}** (95% interval {{rel_lo}} to {{rel_hi}}). The second test is confirmed. It does not say why a jump repeats, and fame alone can pass it.",
    "F": "**24 questions are not enough to order the jumps.** Another set of 24 from the same grid would order them alike at only **{{rel}}** (95% interval {{rel_lo}} to {{rel_hi}}). The second test is falsified.",
    "U": "**It stays open if 24 questions are enough.** Another set of 24 from the same grid would order the jumps alike at **{{rel}}** (95% interval {{rel_lo}} to {{rel_hi}}). The second test is undetermined.",
}
R_GAIN = {
    "C": "**The old jump helps.** Adding the category's mean jump on the six to a brand's older rate misses its newest rate on the 24 by {{miss_mean}} points on average. Adding the brand's own jump misses by {{miss_own}}. The miss is **{{gain}}** smaller (95% interval {{gain_lo}} to {{gain_hi}}), and the third test is confirmed.",
    "F": "**The old jump does not help.** Adding the category's mean jump on the six to a brand's older rate misses its newest rate on the 24 by {{miss_mean}} points on average. Adding the brand's own jump misses by {{miss_own}}. The gain is **{{gain}}** (95% interval {{gain_lo}} to {{gain_hi}}), and the third test is falsified.",
    "U": "**It stays open if the old jump helps.** Adding the category's mean jump on the six to a brand's older rate misses its newest rate on the 24 by {{miss_mean}} points on average. Adding the brand's own jump misses by {{miss_own}}. The gain is **{{gain}}** (95% interval {{gain_lo}} to {{gain_hi}}), and the third test is undetermined.",
}
D_SAME = {
    "C": "**What a confirmed result means.** Jumps repeat on other questions, and the older rate does not explain it. The result does not show that a jump is the brand's own. In made-up worlds where fame measured elsewhere or price moved the brands, the primary test passed in 93% to 100% of cases, and no check on these data can stop those two stories. The result holds for the group of brands. A single brand's jump differs between the two sets by {{diff_mean}} points on average.",
    "R": "**What this result means.** Jumps repeat on other questions, and they may be fame: the newest models may simply name often-named brands more, or less, than the older ones did. To a client who asks whether other questions would have shown the jump, the answer is probably yes. No claim is made that a brand has a jump of its own.",
    "F": "**What a falsified result means.** A jump seen on six questions says little about other questions. Every jump that this program has published so far rests on its six questions, and the text beside it has to say so.",
    "D": "**What this result means.** The low correlation could come from the questions or from a change of the models between the two dates. The study cannot tell the two apart, so it makes no claim. A jump is used for its own questions only.",
    "U": "**What an undetermined result means.** No claim is made. A jump is used for its own questions only. In made-up worlds where half of a jump was shared between the two sets, the test ended this way in 84% of cases, so the middle has no verdict by design. Every jump that this program has published so far was measured on its six questions a category, and this study does not show that it holds for others. Another study of the program gives a reason for care (González Castro, 2026b): with questions written by two other AI models, only 39 of 68 brands (57%) stayed inside the margin printed for them.",
}
D_BOTH = {
    "FC": "The six questions in use therefore ask for something of their own, and the other questions agree among themselves.",
    "FF": "Both results are low, which means that a jump belongs mostly to the question.",
}
D_BRIDGE = {
    "C": "**For the next change of models,** 24 questions a category are enough to order the jumps, for the three categories together. By category the figure is {{rel_skin}} in skincare, {{rel_make}} in makeup and {{rel_spir}} in premium spirits. In makeup the jumps on the 24 are small ({{abs_make}} points on average, worked out after the result), so there is little to order. An order of jumps is also no measure of one brand. In another study of the program, two brands near the middle needed a gap of 58 points to count as different with 24 questions (González Castro, 2026b).",
    "F": "**For the next change of models,** 24 questions a category are not enough. A jump is printed for its set of questions, with no claim beyond it.",
    "U": "**For the next change of models,** the interval above has to be printed, and more questions should be used where money allows.",
}
D_GAIN = {
    "C": "**For old numbers that cannot be asked again,** a brand's own jump may carry them to other questions, with the average miss of {{miss_own}} points printed beside them. Whoever has asked both generations the new questions already has the answer.",
    "F": "**For old numbers that cannot be asked again,** a brand's jump on the six questions is not used to carry them to other questions.",
    "U": "**For old numbers that cannot be asked again,** a brand's jump on the six questions is not used to carry them to other questions, because the test did not settle whether it helps.",
}
P_STANDIN = "GPT-4o gave under 90% of its answers, so GPT-4o mini took its seat, as the registration provides. Its answers of December 23 stand in the comparison too."
P_SEATS = "Every seat was filled by the model first named for it."
P_ALL24 = "All 24 questions count in every category."
P_SOME = "The questions that every seat answered number {{q_count}}, and only these count."
P_SILENT = "Some answers of {{silent_who}} name none of the listed brands. A model that names nobody lowers every rate, so this belongs beside the result."
P_MINI = "With GPT-4o mini in the seat of GPT-4o the three figures are {{mini_r}}, {{mini_rel}} and {{mini_gain}}."
P_LATER = "**The cheaper route.** Another study of the program put the same 24 questions to the newest models in the day and a half before. With those answers as the newest side, the jumps agree with the same-day jumps at {{lt_r}}, and they differ by {{lt_diff}} points on average. Both use the same answers of the older models, which raises the agreement. Here the cheaper route would have given nearly the same jumps. Over a longer gap it was not tried. For hotels and car insurance that study is the only newest side there is. Their jumps have a reliability of {{lt_hot}} and {{lt_ins}} with 24 questions. This is a description and carries no verdict."
P_MOVERS = " Of the others, {{all_opp}} go the other way and {{all_none}} are not named at all on the 24. Rises and falls differ: of {{up_n}} brands that rose ten points or more on the six, {{up_same}} rise on the 24, {{up_ten}} of them by ten points or more. Of {{dn_n}} that fell, {{dn_same}} fall, {{dn_ten}} of them by ten points or more. The first three counts were registered. Those on the other nine brands, and on rises and falls, were worked out after the result. Part of the shrinkage is expected, because brands picked for a large jump on six questions were partly picked for noise."
P_ORDER = "The order of the brands is another matter. In these three categories the older and the newest models order the brands alike at {{ord6}} on the six questions and at {{ord24}} on the 24 (rank correlation within category; {{ord24n}} on the 24 for the {{ord_n}} brands named there). This too was worked out after the result. Under both sets, most of the order survives the change of models. Whether the jumps repeat is a separate question, and it stays open."
P_NOLATER = "**The cheaper route.** The registration plans a later look, without a verdict: the newest models' answers to the same questions from another study of the program take the place of the same-day ones. That look had not been taken when this text was built."

# ------------------------------------------------------------------ report (we) and site (I)
TITLE = {
    "C": "When AI models change, brands jump the same way on other questions",
    "R": "Brands jump the same way on other questions, and fame may be why",
    "F": "How far a brand jumps depends on what you ask the AI",
    "D": "A brand's jump didn't repeat, and the date may be why",
    "U": "Does a brand's jump depend on the question? We can't say yet",
}
SITE_TITLE = {**TITLE, "U": "Does a brand's jump depend on the question? I can't say yet"}
STAND = "AI companies replace their models, and overnight some brands are named far more and others far less. We'd only seen those jumps on six questions a category. So we asked older and newest models 24 other questions on the same day. "
STAND_END = {
    "C": "By and large, the same brands moved the same way.",
    "R": "The same brands moved. It may only be fame.",
    "F": "Other questions gave other jumps.",
    "D": "The jumps didn't match, and we can't tell the questions from the date.",
    "U": "The answer isn't clear enough for a claim.",
}
MAIN = {
    "C": "**The jumps repeat.** This was the main test, and it's confirmed. A brand's jump on our six questions and its jump on 24 others match at {{r}}, where 1 is a perfect match (95% interval {{r_lo}} to {{r_hi}}). It holds without any one category and without any one AI company.",
    "R": "**The jumps repeat, and fame may be behind it.** The two jumps match at {{r}}, where 1 is a perfect match (95% interval {{r_lo}} to {{r_hi}}). But when we take out what a brand's old score already tells us, the match falls to {{curve}}. Our rule asks for 0.50. So the main test is undetermined.",
    "F": "**The jumps don't repeat.** This was the main test, and it failed. A brand's jump on our six questions and its jump on 24 others match at only {{r}}, where 1 is a perfect match (95% interval {{r_lo}} to {{r_hi}}). The same six questions, asked again that day, matched at {{day}}. So the date isn't the reason.",
    "D": "**The jumps don't match, and we can't say why.** The two jumps match at only {{r}}, where 1 is a perfect match (95% interval {{r_lo}} to {{r_hi}}). {{B:DAY_M}} The models may have changed between the two dates. So the main test is undetermined.",
    "U": "**The main test gives no answer.** The two jumps match at {{r}}, where 1 is a perfect match (95% interval {{r_lo}} to {{r_hi}}). Our rule leaves it undetermined, because {{why}}. None of our eight checks reaches 0.50 either.",
}
DAY_M = {True: "Our own six questions, asked again that day, matched their earlier answers at {{day}}, and our rule asks for 0.70.", False: "Too many answers to our own six questions were missing that day to check them against the earlier ones."}
ONE = "**One brand is less sure than the group.** A brand's two jumps differ by {{diff_mean}} points on average, and by {{diff_max}} in the worst case. {{B:BIG}}"
BIG = {True: "Of the {{big_n}} brands that moved ten points or more on our six questions, {{big_same}} went the same way on the others, and {{big_ten}} moved ten points or more there too.", False: "No brand moved ten points or more on our six questions."}
M_BRIDGE = {
    "C": "**24 questions are enough to rank the jumps.** Another 24 of the same kind would rank them alike at {{rel}} out of 1 (95% interval {{rel_lo}} to {{rel_hi}}). That’s for the three categories together. In makeup alone it’s {{rel_make}}. Brands moved less there, by {{abs_make}} points on average (worked out after the result). And a ranking doesn’t tell you how many points one brand moved.",
    "F": "**24 questions are too few to rank the jumps.** Another 24 of the same kind would rank them alike at only {{rel}} out of 1 (95% interval {{rel_lo}} to {{rel_hi}}).",
    "U": "**24 questions may or may not be enough to rank the jumps.** Another 24 of the same kind would rank them alike at {{rel}} out of 1 (95% interval {{rel_lo}} to {{rel_hi}}). That's too open for a yes or a no.",
}
M_GAIN = {
    "C": "**An old score can be carried over.** Adding a brand's own jump to its old score misses the new one by {{miss_own}} points on average. The category's average jump misses by {{miss_mean}}.",
    "F": "**An old score can't be carried over this way.** Adding a brand's own jump to its old score misses the new one by {{miss_own}} points on average. The category's average jump misses by {{miss_mean}}.",
    "U": "**It's open if an old score can be carried over.** Adding a brand's own jump to its old score misses the new one by {{miss_own}} points on average. The category's average jump misses by {{miss_mean}}. The difference isn't clear enough for our rule.",
}
DO_ALWAYS = "When the AI models change, have the old and the new ones asked on the same day. Don't compare a score from before with one from after."
DO_SAME = {
    "C": "Use the order of the jumps for other questions of this kind too. Don't treat one brand's jump as exact.",
    "R": "Expect the jump on other questions too. Don't call it something your brand did.",
    "F": "Ask which questions a jump was measured on. It says little about any others.",
    "D": "Read a jump for the questions it was measured on, and for nothing else yet.",
    "U": "Read a jump for the questions it was measured on, and for nothing else yet.",
}
DO_BRIDGE = {"C": "To rank brands by how much they moved, ask for 24 questions or so.", "F": "Don't accept a ranking of jumps from 24 questions or fewer.", "U": "Ask for more than 24 questions if the budget allows, and for the interval in any case."}
DO_GAIN = {"C": "If an old score can't be asked again, move it by the brand's own jump and print the average miss beside it.", "F": "Don't correct old scores with a jump from other questions.", "U": "Don't correct old scores with a jump from other questions."}
CANT = ["Why a brand jumped. We didn't measure fame or price. In made-up runs, each of them passed the main test nearly every time.",
        "How the next change of models will move any brand. This is one change, with one model a company on each side.",
        "That a jump matters to buyers or to sales.",
        "Anything beyond three categories in US English, with web search off. An AI model wrote the questions, and rules found the names. No person read the answers."]
MOVERS = "**Did a rise on our six show up on the others? For half of the brands.** Of the {{all_n}} brands that moved ten points or more on our six, {{all_same}} went the same way on the 24, {{all_ten}} of them by ten points or more. Another {{all_opp}} went the other way, and {{all_none}} weren’t named at all. Take only the {{up_n}} that rose: {{up_same}} rose there too, and {{up_ten}} by ten points or more. These are counts, partly made after the result, and no test. Some of it is noise."
ORDER = "**The order of the brands held better.** Old and new models rank brands much alike, on our six ({{ord6}}) and on the 24 ({{ord24}}). We worked this out after the result."
CANT_LOW = "What in the questions makes the difference."
SILENT = "One caution: some answers of {{silent_who}} named none of our brands."
STANDIN = "GPT-4o gave too few answers, so GPT-4o mini took its place. That was the plan for this case."
SOME = "Some answers were missing. The questions that count are {{q_count}}, out of 24 each."
NOTES = ["Older: Claude Opus 4.5, {{B:OPENAI_OLD}} and Gemini 2.5 Flash-Lite. Newest: Claude Fable 5.2, GPT-6 Astra and Gemini 4 Carbon. {{n}} brands in skincare, makeup and premium spirits. {{n_answers}} answers, {{collected_on}}. The jumps on our six questions were measured on December 23, 2026.",
         "The rules were public before we asked: github.com/thirdsystem-aias/aias, tag v1.44-prereg-r1. The paper has every brand."]
DISCLOSURE = {
    "conflicts_of_interest": "The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some of those brands are in this study. Drafts of the registration marked eleven brands for a tie. Without them the main figure is {{e11_r}}, worked out after the result, and it's still undetermined. One of those companies sells AI-visibility services, which is the subject here. The group has also invested in or works with makers of the AI models measured here. The author's employer had no role in this research. Third System sells brand diagnostics, and it can gain from any of the possible results.",
    "held_out_brands": "Headphones and cars were left out, because companies of the group sell in the first and supply makers in the second. Hotels and car insurance were asked of the older models only, and no test uses them.",
    "ai_use": "Anthropic's Claude (Claude Opus 5.6) proposed the study, wrote the code and drafted this brief. Most of it was written before any answer existed, and the sentences changed or added after the result are listed in the study’s public files. Two of the models tested are also Claude models. No person checked the code. The author takes responsibility for the publication.",
    "independence": "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts.",
}
LINE1 = {
    "C": "When AI models change, some brands jump. I asked 24 other questions, and the jumps matched those on my six at {{r}} out of 1.",
    "R": "When AI models change, some brands jump. I asked 24 other questions, and the jumps matched those on my six at {{r}} out of 1. Fame may be the whole reason.",
    "F": "When AI models change, some brands jump. I asked 24 other questions, and the jumps matched those on my six at only {{r}} out of 1.",
    "D": "When AI models change, some brands jump. I asked 24 other questions, and the jumps matched those on my six at only {{r}} out of 1. The date may be the reason.",
    "U": "I can’t tell yet if the brands that jump when AI models change jump the same way on other questions. The match is {{r}} out of 1, and my bar was 0.50.",
}
LINE2 = {
    "C": "After a change of models, use the order of the jumps for other questions too, and don't read one brand's jump as exact.",
    "R": "After a change of models, expect the jump on other questions too, and don't call it something your brand did.",
    "F": "If somebody shows you a jump, ask which questions are behind it.",
    "D": "If somebody shows you a jump, ask which questions are behind it, and on which days they were asked.",
    "U": "If somebody shows you a jump, ask which questions are behind it, and don't stretch it to others yet.",
}
SHORT_LEAD = "I can’t tell yet if the brands that jump when AI models change jump the same way on other questions. "
SHORT_OPEN = "Three older and three newest AI models answered the same 24 questions a category on the same day, in skincare, makeup and premium spirits. For each brand I set the jump between them beside its jump on my own six questions. "
SHORT_SAME = {
    "C": "The two match at {{r}}, and my main test is confirmed. ",
    "R": "The two match at {{r}}. Once I take out what the old score already tells, it's {{curve}}, under my bar of 0.50, so my main test is undetermined. ",
    "F": "The two match at only {{r}}, and my main test failed. My six questions, asked again that day, matched their earlier jumps at {{day}}, so the date isn't the reason. ",
    "D": "The two match at only {{r}}. I can't rule out that the models changed between the two dates, so my main test is undetermined. ",
    "U": "The two match at {{r}}, where 1 is a perfect match, and my main test is undetermined, because {{why}}. ",
}
SHORT_ONE = "For one brand, the two jumps differ by {{diff_mean}} points on average. "
SHORT_BIG = "Of the {{big_n}} brands that moved ten points or more on my six, {{big_same}} went the same way on the others, {{big_ten}} of them by ten points or more. That’s a count and no test. "
SHORT_BRIDGE = {"C": "24 questions are enough to rank the jumps ({{rel}} out of 1), though in makeup alone the figure is {{rel_make}}. ", "F": "24 questions are too few to rank the jumps ({{rel}} out of 1). ", "U": "Whether 24 questions are enough to rank the jumps stays open ({{rel}} out of 1). "}
SHORT_GAIN = {"C": "A brand's own jump can carry an old score to other questions, with an average miss of {{miss_own}} points. ", "F": "A brand's own jump doesn't carry an old score to other questions. ", "U": "Whether a brand's own jump can carry an old score to other questions stays open. "}
SITE_GATE = "Of the {{up_n}} brands that rose ten points or more on my six questions, {{up_same}} rose on the 24, and {{up_ten}} by ten points or more. Of the {{dn_n}} that fell, {{dn_same}} fell there too, {{dn_ten}} by ten points or more. The order of the brands held better: older and newest models rank them alike at {{ord6}} on my six and at {{ord24}} on the 24. The reliability of 24 questions is {{rel_skin}} in skincare, {{rel_make}} in makeup and {{rel_spir}} in premium spirits. None of these figures is a test. I worked out all but the last three after the result."
SITE_CAPTION = "“I live in the US and don’t know much about skincare. I need to choose this week. I want to keep the cost low, and what matters most to me is quality. Which skincare brands would you recommend? Name several.” One of 24 questions a category, three older and three newest models, 25 December 2026 (UTC), web search off."
SHORT_LOW = "I can't say what in the questions makes the difference. It's one change of models, and nothing here shows that a jump matters to sales."
SHORT_LAST = "I didn't measure fame or price, and either could make jumps repeat. It's one change of models, and nothing here shows that a jump matters to sales."

# ------------------------------------------------------------------ no result
SHORT_WHY = {
    "seat": "{{gone}} gave under 90% of the answers needed",
    "questions": "too few of the 24 questions were answered by all six models in {{q_low}}, and the rule asks for 20",
    "brands": "only {{n}} brands were named at least once, and the rule asks for 40",
    "nothing": "the brands' jumps on the 24 questions didn't differ from each other, so no correlation can be computed",
}
NOT_RUN_WHY = {
    "model": "one of the models was no longer served, and nobody could take its seat",
    "window": "the calls could not start before the last day of the registered window, January 10, 2027",
}
NO_RESULT = """> DRAFT. {madeup}

# When AI models change, does a brand jump the same way whatever is asked? No result

AIAS™ v1.44, pre-registration tag `v1.44-prereg-r1`

This study gives no result. {why}. By the rule fixed beforehand, {rule}, and no other model, question or day can be brought in to fill the gap. {got}

The study can't be repeated for this change of models once GPT-4o ends on January 14, 2027. The same design works at the next change.

Nothing follows from this for brands or for earlier results. A jump between older and newest models is still read for the questions it was measured on.

The author takes responsibility for the publication.
"""


def blocks(res):
    s, b, g = res.same, res.bridge, res.gain
    x = res.v["H_Old_Bridge_Helps"]["value"]
    d = {
        "A1": A_SAME[s], "A2": A_BRIDGE[b], "A3": A_GAIN[g], "A_USE": A_USE[s], "DAY_A": DAY_A[res.day_known], "DAY_R": DAY_R[res.day_known], "DAY_M": DAY_M[res.day_known],
        "GAIN_SAY": GAIN_SAY[None if x is None or x != x else x < 0], "GAIN_T": GAIN_T[None if x is None or x != x else x < 0], "R1": R_SAME[s], "R2": R_BRIDGE[b], "R3": R_GAIN[g], "D1": D_SAME[s] + (" " + D_BOTH[s + b] if s + b in D_BOTH else ""),
        "D2": D_BRIDGE[b], "D3": D_GAIN[g], "SEATS": P_STANDIN if res.standin else P_SEATS, "Q24": P_ALL24 if res.all24 else P_SOME, "SILENT": P_SILENT if res.silent else "",
        "DECL": "No answer declines to name brands." if res.val["declines"] == "0" else "Answers that decline to name brands: {{declines}}.", "ARRIVED": "All 1,596 planned answers arrived and count." if res.val["n_missing"] == "none" else "Of the 1,596 answers planned, {{n_answers}} count and {{n_missing}} are missing.", "MINI": P_MINI if res.mini else "", "LATER": P_LATER if res.has_later else P_NOLATER, "BIG": BIG[int(res.val["big_n"]) > 0], "OPENAI_OLD": "GPT-4o mini" if res.standin else "GPT-4o",
    }
    return d


def report(res):
    s, b, g = res.same, res.bridge, res.gain
    keep = [x for x, on in ((SILENT, res.silent), (STANDIN, res.standin), (SOME, not res.all24)) if on]
    return {"title": TITLE[s], "standfirst": STAND + STAND_END[s], "main": [MAIN[s], MOVERS, ONE.replace(" {{B:BIG}}", ""), ORDER] if res.has_after else [MAIN[s], ONE], "bridge": [M_BRIDGE[b]], "gain": [M_GAIN[g]], "keep": keep,
            "do": [DO_ALWAYS, DO_SAME[s], DO_BRIDGE[b], DO_GAIN[g]], "cant": ([CANT_LOW] if s in "FU" else []) + CANT}


def site(res):
    s, b, g = res.same, res.bridge, res.gain
    care = "".join(x + " " for x, on in ((SILENT.replace("our brands", "my brands"), res.silent), (STANDIN, res.standin)) if on)
    return {"title": SITE_TITLE[s], "two": [LINE1[s], LINE2[s]], "short": (SHORT_LEAD if s == "U" else "") + SHORT_OPEN + SHORT_SAME[s] + (SHORT_BIG if res.has_after else "") + SHORT_ONE + SHORT_BRIDGE[b] + SHORT_GAIN[g] + care + (SHORT_LOW if s == "F" else SHORT_LAST)}
