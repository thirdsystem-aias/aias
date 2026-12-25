"""The paper's text for every outcome of v0.75, written on December 23, 2026, before any answer of the study existed. Academic register.

blocks(res) picks the blocks that fit the verdict file, so nobody chooses words after seeing numbers. {{key}} is a printed value of
values_v0_75.py. C, M, F and U stand for confirmed, marginal, falsified and undetermined. H1 is H_Transfer, H2 H_Typical, H3 H_Six.
H1 and H3 are undetermined only when the whole study is: then no number exists and SHORT is used. NOT_RUN is for a study that never began."""

HELD = "For {{inside}} of {{n_t}} brands ({{held}}), the rate under this study's questions and the rate under the other authors' questions differ by no more than the margin allows"

# ---------------------------------------------------------------- abstract
A1 = {
    "C": "The main test asked whether that margin holds for questions by other authors in the consumer categories, and it is confirmed. " + HELD + ", at or above the bar of 90%.",
    "M": "The main test asked whether that margin holds for questions by other authors in the consumer categories, and it is marginal. " + HELD + ", between the bars of 80% and 90%.",
    "F": "The main test asked whether that margin holds for questions by other authors in the consumer categories, and it is falsified. " + HELD + ", below the bar of 80%.",
}
A_MARGIN = {
    "C": "A brand named in half of the answers gets a margin of {{n6}} with six questions and {{n36}} with 36.",
    "M": "By a rule fixed in advance the margins are widened. A brand named in half of the answers gets {{w36}} with 36 questions, where the questions of one author alone would give {{n36}}.",
    "F": "By a rule fixed in advance the margins are widened. A brand named in half of the answers gets {{w36}} with 36 questions, where the questions of one author alone would give {{n36}}.",
}
A2 = {
    "C": "In hotels and car insurance the six questions in use order brands about as well as six drawn at random (confirmed, as expected).",
    "M": "In hotels and car insurance it stays open whether the six questions in use order brands as well as six drawn at random (marginal).",
    "F": "In hotels and car insurance the six questions in use order brands less well than six drawn at random (falsified, against expectation).",
    "U": "The test of the six questions in use is undetermined.",
}
A3 = {
    "C": "Six questions of one kind order brands with a reliability of {{rel6}} (95% interval {{rel6_lo}} to {{rel6_hi}}; confirmed, as expected).",
    "M": "Six questions of one kind order brands with a reliability of {{rel6}} (95% interval {{rel6_lo}} to {{rel6_hi}}; marginal).",
    "F": "Six questions of one kind order brands with a reliability of {{rel6}} (95% interval {{rel6_lo}} to {{rel6_hi}}; falsified, against expectation).",
}
A_USE = {
    "C": "A score of this kind can carry a margin, for questions of this kind.",
    "M": "A score of this kind needs a margin that allows for the author of the questions as well as for their number.",
    "F": "Another set of questions brings an error that more questions of one kind do not remove.",
}

# ---------------------------------------------------------------- 3.1 answers
SILENT = {
    True: "An answer that names no listed brand counts as naming none of them. There were {{silent_total}} ({{silent_all}}), and they reach 5% or more of the answers of {{silent_who}}. The result is read with that reservation, because such answers lower the rates of every brand at once.",
    False: "An answer that names no listed brand counts as naming none of them. There were {{silent_total}} ({{silent_all}}), below 5% for every model.",
}
LEFT = {
    True: "By the registered rule {{left_out}} left the tests, because too many of its questions lacked answers. {{n_cat}} categories remain.",
    False: "All five categories stay in the tests.",
}

# ---------------------------------------------------------------- 3.2 H1
R1 = {
    "C": "H1 is confirmed. " + HELD + ". The bar was 90% and the nominal value is 95%. By category the share is {{held_cat}}. The squared differences between the two rates are {{spread}} times what the margin formula expects.",
    "M": "H1 is marginal. " + HELD + ". The bars were 90% for a confirmation and 80% for a falsification, and the nominal value is 95%. By category the share is {{held_cat}}. The squared differences between the two rates are {{spread}} times what the margin formula expects.",
    "F": "H1 is falsified. " + HELD + ". The bar was 80% and the nominal value is 95%. By category the share is {{held_cat}}. The squared differences between the two rates are {{spread}} times what the margin formula expects.",
}
R1_AUTHORS = "With the 14 questions of the first author alone the share is {{held_first}}, and with the 14 of the second it is {{held_second}}. These two figures carry no verdict. Brands that are rarely named stay inside the margin easily and raise the share. In the archive all 25 brands named in under 10% of answers were inside."
R1_SERVICES = {
    True: "In hotels and car insurance the comparison rests on two of the three models and on 14 questions a category from an earlier study. There the margin holds for {{held_services}} of {{n_services}} brands, also without a verdict.",
    False: "The descriptive comparison in hotels and car insurance could not be made.",
}
STYLE = {
    "C": "Since H1 is confirmed, the printed margins contain no term for the author of the questions. The term is estimated at {{style}}.",
    "M": "By the registered rule the printed margins now contain the author term, estimated at {{style}}. It is the part of a brand's variation that further questions by the same author do not reduce. The widened margin describes the average over many authors, and a single other author can differ by more. It is worked out from these same answers, so this study does not test it.",
    "F": "By the registered rule the printed margins now contain the author term, estimated at {{style}}. It is the part of a brand's variation that further questions by the same author do not reduce. The widened margin describes the average over many authors, and a single other author can differ by more. It is worked out from these same answers, so this study does not test it.",
}

# ---------------------------------------------------------------- 3.3 margins
MARGIN = {
    "C": "The question factor is {{kappa}} (95% interval {{kappa_ci}}). Table 4 turns it into margins. Two brands of one category that stand near one half differ by more than chance if their rates are {{mgap6}} points apart with six questions, and {{mgap36}} points with 36.",
    "M": "The question factor is {{kappa}} (95% interval {{kappa_ci}}). Table 4 turns it into margins, without and with the author term. The second set is the one to print. Two brands of one category that stand near one half differ by more than chance if their rates are {{mgap6}} points apart with six questions, and {{mgap36}} points with 36.",
    "F": "The question factor is {{kappa}} (95% interval {{kappa_ci}}). Table 4 turns it into margins, without and with the author term. The second set is the one to print. Two brands of one category that stand near one half differ by more than chance if their rates are {{mgap6}} points apart with six questions, and {{mgap36}} points with 36.",
}
ZERO = "A brand that six questions never bring up could still have a rate of up to {{zero6}}."
AGAIN = "Asking the same six questions again within days moves a brand near one half by at most {{again6}} points in 95% of cases. A change between two waves carries the error of both, so it has to exceed {{change6}} points. These two figures leave out any change of the models over months."
CHECK = "Within one author's questions the formula can be checked directly. The margin printed from six questions of the bank, with one point of tolerance, holds the rate of the other 30 for {{printed_held}} of brands."
LEVELS = {
    True: "The 36 questions are built from 16 levels. If those levels are themselves treated as a draw from many more, the margins become {{wide_factor}} times as wide.",
    False: "",
}

# ---------------------------------------------------------------- 3.4 H2, 3.5 H3
R2 = {
    "C": "H2 is confirmed. Over {{n_y}} brands, the six questions in use agree with the bank at {{cur}}, and six questions drawn from the bank agree with the rest of it at {{ran}} ({{ran_lo}} to {{ran_hi}} in 95% of draws). The loss is {{loss}} and P is {{p}}. The archive had led to this expectation.",
    "M": "H2 is marginal. Over {{n_y}} brands, the six questions in use agree with the bank at {{cur}}, and six questions drawn from the bank agree with the rest of it at {{ran}} ({{ran_lo}} to {{ran_hi}} in 95% of draws). The loss is {{loss}} and P is {{p}}. The archive had led to the expectation of a confirmation.",
    "F": "H2 is falsified. Over {{n_y}} brands, the six questions in use agree with the bank at {{cur}}, and six questions drawn from the bank agree with the rest of it at {{ran}} ({{ran_lo}} to {{ran_hi}} in 95% of draws). The loss is {{loss}} and P is {{p}}. This goes against the archive, where the six had fitted another set of questions well.",
    "U": "H2 is undetermined, because {{left_out}} left the tests and the registration asks for both service categories.",
}
SPIRITS = {
    "misfit": "In premium spirits the six agree with the bank at {{sp_cur}} and six drawn at random at {{sp_ran}}. The archive had shown the same misfit. These six questions ask about critics, competitions and hidden gems.",
    "open": "In premium spirits the six agree with the bank at {{sp_cur}} and six drawn at random at {{sp_ran}}. The misfit of the archive appears here in a weaker form.",
    "fits": "In premium spirits the six agree with the bank at {{sp_cur}} and six drawn at random at {{sp_ran}}. The misfit that the archive had shown does not appear against this bank.",
    "out": "Premium spirits left the tests, so the misfit that the archive had shown there could not be looked at again.",
}
CONSUMER = "Over the consumer categories together the figures are {{seen_cur}} and {{seen_ran}}, and over all categories {{all5_cur}} and {{all5_ran}}. They were close to known before the study and carry no verdict."
NEVER = "The six questions in use never bring up {{never}} of the brands, and the bank names {{never_bank}} of those at least once."
R3 = {
    "C": "H3 is confirmed. Six questions order the brands of a category with a reliability of {{rel6}} (95% interval {{rel6_lo}} to {{rel6_hi}}), against bars of 0.70 for the value and 0.50 for the lower end. By category it is {{rel_cat}}.",
    "M": "H3 is marginal. Six questions order the brands of a category with a reliability of {{rel6}} (95% interval {{rel6_lo}} to {{rel6_hi}}), and the bars were 0.70 for the value and 0.50 for the lower end. By category it is {{rel_cat}}.",
    "F": "H3 is falsified. Six questions order the brands of a category with a reliability of {{rel6}} (95% interval {{rel6_lo}} to {{rel6_hi}}), and the whole interval lies below 0.70. By category it is {{rel_cat}}.",
}
R3_MORE = "Twelve questions give {{rel12}} ({{rel12_ci}}) and 24 give {{rel24}} ({{rel24_ci}})."
R3_NOTE = "Reliability is high when a category holds a few giants and many brands that are never named. It says little about two brands in the middle, which is why the smallest gap is reported beside it."

# ---------------------------------------------------------------- 3.6 sources, days, parts
SHARES = {
    True: "Of the variance of single answers, {{sh_b}} lies between brands and {{sh_q}} in brands' differences from one question to another. A further {{sh_qm}} depends on both the question and the model, {{sh_r}} on the run, and {{sh_m}} on the model alone. Questions weigh more than runs, so another question is worth more than another answer to the same one.",
    False: "Of the variance of single answers, {{sh_b}} lies between brands and {{sh_q}} in brands' differences from one question to another. A further {{sh_qm}} depends on both the question and the model, {{sh_r}} on the run, and {{sh_m}} on the model alone. Runs weigh at least as much as questions here, which earlier data had not suggested.",
}
PART = {
    True: "Among the five parts of a question, {{top_part}} moves brands most, with {{top_share}} of the movement between questions.",
    False: "No single part of a question accounts for a tenth of the movement between questions. The combination matters more than any part.",
}
DAYS = {
    "more": "Answers of different days differ in {{day_across}} of cells and answers of one day in {{day_same}}, a small excess that its interval separates from zero. The order of brands on the two days agrees at {{day_order}}.",
    "less": "Answers of different days differ in {{day_across}} of cells and answers of one day in {{day_same}}, so a second day added no variation. The order of brands on the two days agrees at {{day_order}}.",
    "alike": "Answers of different days differ in {{day_across}} of cells and answers of one day in {{day_same}}, which cannot be told apart. The order of brands on the two days agrees at {{day_order}}.",
}
PARTS = {
    True: "The share of brands that the margin holds runs from {{parts_lo}} to {{parts_hi}} over parts of the data. It falls in another band of the rule in these cases: {{parts_other}}. The verdict of H1 depends on such choices to that extent.",
    False: "The share of brands that the margin holds runs from {{parts_lo}} to {{parts_hi}} over parts of the data, and it stays in the same band of the rule throughout.",
}

# ---------------------------------------------------------------- 4 discussion
D1 = {
    "C": "A brand's rate can carry a margin that means something beyond the questions behind it. Two other authors had written their questions without this study in mind, and the rates they give fall within the margin about as often as the bar asked. The archive had pointed the other way. One reading is that a balanced bank averages over needs, budgets and buyers, and that a set of six does not.",
    "M": "The margin made from one author's questions is too narrow for another author's. Two to four times as many brands fall outside it as a 95% margin allows, and the study cannot say whether it would vanish with a better bank. Until that is known, the cautious course is the registered one, in which the margin is widened before it is printed.",
    "F": "A margin made from one author's questions does not cover another author's. More than four times as many brands fall outside it as a 95% margin allows. More questions from the same source make a rate look precise and leave this error where it was. A reader who is told that a brand appears in 40% of answers has therefore been told something about the questions as well as about the brand.",
}
D1B = {
    "C": "Jack et al. (2026) doubt that counts over a fixed set of prompts measure visibility, since single rewordings change most of a list. The present result does not contradict their data. It suggests that the changes average out over a bank of questions, for rates and with search off.",
    "M": "Jack et al. (2026) doubt that counts over a fixed set of prompts measure visibility, since single rewordings change most of a list. The present result gives their doubt a size. Averaging over a bank removes much of the variation and leaves a part that the questions of one bank have in common.",
    "F": "Jack et al. (2026) doubt that counts over a fixed set of prompts measure visibility, since single rewordings change most of a list. The present result supports a part of that doubt. Averaging over a bank removes the variation of single questions, and it does not remove what the questions of one bank have in common.",
}
OTHER = {
    "C": "Other explanations of the agreement remain. All the authors are AI models, and they may share habits that no buyer has. The brands on the lists are mostly well known, and fame alone is enough for this result. In simulations run before the scoring, an AI that names brands by fame alone, whatever the question, was confirmed on H1 and on H3 in 60 of 60 cases and on H2 in 97%. The result says that brands keep their rates over questions, and it does not say why. The simulations also show that the test would rarely confirm if the other authors leaned even a little their own way, but it cannot see a leaning that all authors share.",
    "M": "Other explanations of the shortfall remain. The other authors' questions were asked {{days_since}} earlier, so a part of the difference may be one of time. Their questions describe situations, and the bank describes needs and budgets, so the difference may lie in the subject more than in the author. The study cannot separate the two.",
    "F": "Other explanations of the difference remain. The other authors' questions were asked {{days_since}} earlier, so a part of the difference may be one of time. Their questions describe situations, and the bank describes needs and budgets, so the difference may lie in the subject more than in the author. The study cannot separate the two, and for a reader of scores both have the same effect.",
}
D2 = {
    "C": "For the six questions in use, the picture of the archive holds. No clear loss was found in hotels and car insurance, and a modest one could have been missed.",
    "M": "For the six questions in use, hotels and car insurance stay open. A test with {{n_y}} brands misses modest losses often, and the registration had said so.",
    "F": "For the six questions in use, hotels and car insurance are a surprise. They order brands in a way of their own there, and earlier scores in these two categories describe that kind of question.",
    "U": "For the six questions in use, this study adds nothing on hotels and car insurance.",
}
D2S = {
    "misfit": "In premium spirits they do not serve, in the archive and here. Scores in that category describe a taste for rare and praised bottles as much as a brand's place among buyers' questions.",
    "open": "In premium spirits the doubt raised by the archive stays.",
    "fits": "In premium spirits the archive and this bank disagree, and the doubt stays until a third set of questions is asked.",
    "out": "In premium spirits the doubt raised by the archive stays.",
}
D3 = {
    "C": "That six questions order brands reliably was expected. It should not be read as precision. A reliable order and a wide margin occur together when brands lie far apart.",
    "M": "Whether six questions are enough to order brands stays open, which the archive had not led one to expect. A bank asks for more unusual needs than the archive did, and that may be the reason.",
    "F": "Six questions are too few to order brands, against what the archive had suggested. A bank asks for more unusual needs than the archive did, and that may be the reason.",
}
PRACT = {
    "C": "For practice, a report can print a margin beside every rate, with the words \"other questions of this kind\". Two brands inside the smallest gap should be shown as level.",
    "M": "For practice, a report should print the widened margin beside every rate and name the author of its questions. Two brands inside the smallest gap should be shown as level.",
    "F": "For practice, a report should print the widened margin beside every rate, name the author of its questions and publish them. Two brands inside the smallest gap should be shown as level. Questions by more than one author may help more than further questions by the same one.",
}
SIX_USE = {
    "C": "Six questions remain usable for the order of a category.",
    "M": "New work should use at least 12 questions a category.",
    "F_yes": "New work should use {{need}} questions a category, the smallest number examined that reaches a reliability of 0.70.",
    "F_no": "None of the numbers examined, up to 24, reaches a reliability of 0.70, so new work needs more questions than that.",
}
F1 = {
    "C": "The next step is a set of questions from real buyers. If their questions also fall within the margin, the words \"of this kind\" can go.",
    "M": "The next step is several authors for one bank, people among them, so that the author term is measured on more than three sources.",
    "F": "The next step is several authors for one bank, people among them, so that the author term is measured on more than three sources and can be brought down by design.",
}

SHORT = "The three tests are undetermined, because {why}. By the registered rule no margin is computed and no table of brands is published as a result. The answers that did arrive are in the public file. No other model was brought in and no question was replaced, since the registration allows neither."
SHORT_WHY = {
    "model": "at least one of the three models gave fewer than 90% of its answers ({{n_missing}} of the 1,890 are missing)",
    "categories": "fewer than four of the five categories kept enough questions with answers ({{left_out}} left the tests)",
}
NOT_RUN = "The study did not take place. {why} The margin of a brand's rate over other questions was to be measured with three named models, and no study question was sent. No result of any kind exists, and nothing can be concluded from the study."
NOT_RUN_WHY = {
    "served": "The check made before the collection found that one of the three models was no longer served, and the registration allows no substitute.",
    "window": "The last day for sending requests, January 24, 2027, passed before the collection could start.",
}


SEEDS = {
    True: "This label depends on the random draw. Of 200 seeds, only {{seeds}} give it, and it should be read with that in mind.",
    False: "The label does not hang on the random draw: {{seeds}} of 200 seeds give it.",
    None: "",
}
SPELLINGS = {
    "none": "The reader has one known gap, since it takes NARS and Rhode only in their usual capitals. No answer writes them in another way.",
    "same": "The reader has one known gap, since it takes NARS and Rhode only in their usual capitals. In {{spell_n}} answers one of them is written in another way and is not counted. With those answers counted, {{spell_held}} of brands are inside the margin of H1 and no label changes.",
    "moves": "The reader has one known gap, since it takes NARS and Rhode only in their usual capitals. In {{spell_n}} answers one of them is written in another way and is not counted. With those answers counted, {{spell_labels}}. The registered labels stand, and they should be read with this in mind.",
}
EARLIER = {
    "C": "No verdict of an earlier study changes. Scores printed before this study carried no margin of this kind.",
    "M": "No verdict of an earlier study changes. Scores printed before this study carried no margin of this kind, so small differences between brands in them should be read as level.",
    "F": "No verdict of an earlier study changes. Scores printed before this study carried no margin of this kind, so small differences between brands in them should be read as level.",
}


def letters(res):
    return tuple(res.h[t][0] for t in ("H_Transfer", "H_Typical", "H_Six"))


def six_use(res):
    s = res.h["H_Six"][0]
    if s == "C" and res.h["H_Transfer"][0] != "C":
        return "Six questions give a usable order among questions of the same kind. This study does not show that the order holds for another kind."
    return SIX_USE[s] if s != "F" else SIX_USE["F_yes" if res.enough else "F_no"]


def blocks(res):
    t, y, s = letters(res)
    return {"A1": A1[t], "A_MARGIN": A_MARGIN[t], "A2": A2[y], "A3": A3[s], "A_USE": A_USE[t],
            "SEEDS": SEEDS[res.seedy if res.typical else None], "SPELLINGS": SPELLINGS[res.spell], "EARLIER": EARLIER[t], "SILENT": SILENT[bool(res.silent)], "LEFT": LEFT[bool(res.left_out)],
            "R1": R1[t], "R1_AUTHORS": R1_AUTHORS, "R1_SERVICES": R1_SERVICES[res.services], "STYLE": STYLE[t],
            "MARGIN": MARGIN[t], "ZERO": ZERO, "AGAIN": AGAIN, "CHECK": CHECK, "LEVELS": LEVELS[res.levels],
            "R2": R2[y], "SPIRITS": SPIRITS[res.spirits], "CONSUMER": CONSUMER, "NEVER": NEVER, "R3": R3[s], "R3_MORE": R3_MORE, "R3_NOTE": R3_NOTE,
            "SHARES": SHARES[res.questions_lead], "PART": PART[res.part_clear], "DAYS": DAYS[res.days], "PARTS": PARTS[res.fragile],
            "D1": D1[t], "D1B": D1B[t], "OTHER": OTHER[t], "D2": D2[y], "D2S": D2S[res.spirits], "D3": D3[s], "PRACT": PRACT[t], "SIX_USE": six_use(res), "F1": F1[t]}
