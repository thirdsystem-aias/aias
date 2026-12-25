"""The paper's text for every outcome of v0.68, written on December 23, 2026, before any answer of the study existed. Academic register.

blocks(res) picks the blocks that fit the verdict file, so nobody chooses words after seeing numbers. {{key}} is a printed value
of values_v0_68.py. C, S, F, M and U stand for confirmed, small change, falsified, marginal and undetermined. H1 is
H_Model_Change (score), H2 H_Carry, H3 H_Model_Change_Item (kappa), H4 H_Model_Change_Ratio, H5 H_Inclusion_Carry.
The undetermined case has three texts: "wide" (the interval allows both no drop and one at the bar), "noisy" (two askings of the
same models agree too little) and "few" (fewer than 25 brands). When a seat is empty there is no number, and SHORT is used."""

CI = "(95% interval {{drop_lo_s}} to {{drop_hi_s}})"
NUMBERS = "Brand order agrees at {{again_s}} between two askings of the same models and at {{across_s}} between the older and the newest ones, over {{n_s}} brands"

# ---------------------------------------------------------------- abstract
A_NOISY = "One round is too noisy to order brands, since two rounds of the same models agree at only {{again_s}}. "
A1 = {
    "C": "H1 is confirmed. " + NUMBERS + ", a drop of {{drop_s}} " + CI + ". Changing the models reordered brands beyond what asking again does.",
    "S": "H1 ends in a small change. " + NUMBERS + ", a drop of {{drop_s}} " + CI + ". Changing the models moved brands beyond what asking again does, by less than the registered bar of 0.10.",
    "F": "H1 is falsified. " + NUMBERS + ", a drop of {{drop_s}} " + CI + ". A change of models lowered the agreement by less than 0.10 beyond what asking again does.",
    "wide": "H1 is undetermined. " + NUMBERS + ", a drop of {{drop_s}} " + CI + ". The interval allows no drop and also one of 0.10 or more.",
    "noisy": "H1 is undetermined. " + NUMBERS + ", a drop of {{drop_s}} " + CI + ". The registration allows no statement about stability when the same models agree with themselves below 0.40.",
    "few": "H1 is undetermined, because only {{n_s}} brands have a score in every round and the registration asks for 25.",
}
A_K = {
    "C": "On agreement question by question (Fleiss' kappa) the drop is {{drop_k}} ({{drop_lo_k}} to {{drop_hi_k}}), confirmed under a rule of its own.",
    "S": "On agreement question by question (Fleiss' kappa) the drop is {{drop_k}} ({{drop_lo_k}} to {{drop_hi_k}}), a small change under a rule of its own.",
    "F": "On agreement question by question (Fleiss' kappa) the drop is {{drop_k}} ({{drop_lo_k}} to {{drop_hi_k}}), falsified under a rule of its own.",
    "U": "On agreement question by question (Fleiss' kappa) the drop is {{drop_k}} ({{drop_lo_k}} to {{drop_hi_k}}), undetermined under a rule of its own.",
}
A_LEVEL = {
    "up": "The score was {{pt_size}} points higher on the newest models on average ({{pt_signed_lo}} to {{pt_signed_hi}}), which carries no verdict.",
    "down": "The score was {{pt_size}} points lower on the newest models on average ({{pt_signed_lo}} to {{pt_signed_hi}}), which carries no verdict.",
    "flat": "The average level of the score showed no clear move ({{pt_signed}} points, {{pt_signed_lo}} to {{pt_signed_hi}}).",
    "none": "",
}
A_USE = {
    "C": "A series of scores should start again when the models behind it are replaced.",
    "S": "For the order of brands, a new baseline is not needed after a change like this one.",
    "F": "With the settings held equal, the order of brands can be carried across a change like this one.",
    "wide": "No new advice follows for a series that crosses a change of models.",
    "noisy": "A single round should not be used to order brands.",
    "few": "No new advice follows for a series that crosses a change of models.",
}
A_WARN = {
    "silent": "The result is read with one reservation: 5% or more of the answers of {{silent_who}} named no listed brand.",
    "cut": "The result is read with one reservation: 5% or more of the answers of {{cut_who}} stopped at the output limit.",
    "both": "The result is read with two reservations: 5% or more of the answers of {{silent_who}} named no listed brand, and 5% or more of those of {{cut_who}} stopped at the output limit.",
    "": "",
}

# ---------------------------------------------------------------- 3.1 the answers
SERVED = {
    True: "Every counted answer came from the model that was asked for, as far as the vendors' own labels tell. No answer was labeled with another model's name.",
    False: "The vendors' labels showed another model in {{other_model}} answers, and these count as missing.",
}
SEAT = {
    True: "GPT-4o did not keep OpenAI's older seat. By the registered rule GPT-4o mini took it, so the older models of every test are {{old_models}}. GPT-4o mini is a smaller model than GPT-4o, and the change at OpenAI is therefore one of size as well as of generation.",
    False: "No stand-in was needed. The older models of every test are {{old_models}}, and the newest are {{new_models}}.",
}
ROUNDS = {
    True: "All four rounds were complete.",
    False: "By the registered rule {{rounds}} of the four rounds count, because in the others at least one seat lost more than a tenth of its answers. Every correlation below rests on those {{rounds}} rounds, and the tests have less power than planned.",
}
SILENT = {
    True: "Answers that name no listed brand count as naming none of them, and most of them come from few models: 5% or more of the answers of {{silent_who}} are of this kind. A model that declines, or that lists brands outside the study, lowers the counts of every brand at once and can move their order. The result is therefore read with this reservation. The counts by model are: {{silent_all}}.",
    False: "Answers that name no listed brand, refusals among them, count as naming none of them. There were {{silent_total}} in all ({{silent_all}}), below 5% for every model.",
}
CUT = {
    True: "The output limit cut {{cut_total}} answers, and 5% or more of the answers of {{cut_who}} were among them. Table 6 repeats the test without these answers.",
    False: "The output limit cut {{cut_total}} answers, below 5% for every model.",
}

# ---------------------------------------------------------------- 3.2 H1
R1 = {
    "C": "H1 is confirmed. " + NUMBERS + ". The drop is {{drop_s}} " + CI + ". The interval lies above zero and its upper end is at or above 0.10. With settings, number of models, number of answers and dates held equal, changing the models reordered brands on the score beyond what asking again does.",
    "S": "H1 ends in the outcome that the registration calls a small change. " + NUMBERS + ". The drop is {{drop_s}} " + CI + ". The interval lies above zero, so changing the models did move the order beyond what asking again does. It ends below 0.10, so the move is smaller than the registered bar.",
    "F": "H1 is falsified. " + NUMBERS + ". The drop is {{drop_s}} " + CI + ". The interval does not lie above zero and ends below 0.10, while the same models agree with themselves well enough for a drop to show. With settings held equal, a change of models lowered the agreement in brand order by less than 0.10 beyond what asking again does, for brands with six mentions.",
    "wide": "H1 is undetermined. " + NUMBERS + ". The drop is {{drop_s}} " + CI + ". The interval includes zero and reaches 0.10 or more, so the study can neither claim a drop nor rule out one of the size that matters.",
    "noisy": "H1 is undetermined. " + NUMBERS + ". The drop is {{drop_s}} " + CI + ". The interval ends below 0.10, which alone would falsify the hypothesis. The registration also asks that two rounds of the same models agree at 0.40 or more, and they do not. When a score hardly agrees with itself, no drop can appear, and its absence says nothing.",
    "few": "H1 is undetermined. Only {{n_s}} brands have a score in every round, and the registration asks for 25. The figures are printed for completeness: agreement of {{again_s}} between two askings, {{across_s}} across the change, and a drop of {{drop_s}} " + CI + ".",
}
NOISY_FIRST = "The first thing to say is that one round of three models and three answers a question is too noisy to order brands on the score. Two rounds within {{hours}} hours agree at only {{again_s}}, below the 0.40 that the registration set as the least acceptable. "
MODEST = "The registration had said that a drop of this size would often stay undetermined with this many brands. In simulation, a world in which one brand in four loses its pattern left the test undetermined in 56% of cases."
NEGATIVE = "A drop below zero means that the order agreed a little better across the change than between two askings, which chance can do."
SIDES = "The older models agree with themselves at {{old_again_s}} and the newest at {{new_again_s}}. Repeat agreement is the geometric mean of the two, which is what two askings would show if the order were the same and one generation were simply noisier."
QUESTIONS = {
    True: "The interval above draws the brands again and keeps the 30 questions. When the questions are drawn again as well, it runs from {{ps_lo}} to {{ps_hi}} and includes zero. The verdict therefore holds for these questions, and other questions could give another answer.",
    False: "The interval above draws the brands again and keeps the 30 questions. When the questions are drawn again as well, it runs from {{ps_lo}} to {{ps_hi}} and stays on the same side of zero.",
}
ALWAYS = "The difference between the last two figures comes mostly from brands named in nearly every answer. The ratio does not exist in a run where a brand is named every time, and the score needs it in two of the three runs unless the brand is never left out."
NULL = {
    True: "The questions alone would give some agreement, because they bring up the same brands in both generations. With the newest models' names dealt out again at random within each question and run, agreement across the change averages {{null_mean}} (95th percentile {{null_p95}}). The observed {{across_s}} is above that (p {{null_p}}), so models of one vendor share something that the questions do not explain.",
    False: "The questions alone would give some agreement, because they bring up the same brands in both generations. With the newest models' names dealt out again at random within each question and run, agreement across the change averages {{null_mean}} (95th percentile {{null_p95}}). The observed {{across_s}} cannot be told apart from that (p {{null_p}}). What carries over could be the questions alone.",
}

# ---------------------------------------------------------------- 3.3 the secondary tests
R2 = {
    "C": "H2 is confirmed: agreement across the change is {{across_s}} (95% interval {{across_lo_s}} to {{across_hi_s}}), at or above the bar of 0.50 that earlier tests of the program used. It has to be read beside {{again_s}}, about the most that these data allow.",
    "M": "H2 is marginal: agreement across the change is {{across_s}} (95% interval {{across_lo_s}} to {{across_hi_s}}), between the lines of 0.30 and 0.50 that earlier tests of the program used. It has to be read beside {{again_s}}, about the most that these data allow.",
    "F": "H2 is falsified: agreement across the change is {{across_s}} (95% interval {{across_lo_s}} to {{across_hi_s}}), below the line of 0.30 that earlier tests of the program used. It has to be read beside {{again_s}}, about the most that these data allow.",
    "U": "H2 is undetermined, because too few brands have a score in every round.",
}
R3 = {
    "C": "H3 is confirmed on question-by-question agreement: the drop on kappa is {{drop_k}} (95% interval {{drop_lo_k}} to {{drop_hi_k}}), from {{again_k}} to {{across_k}} over {{n_k}} brands.",
    "S": "H3 ends in a small change on question-by-question agreement: the drop on kappa is {{drop_k}} (95% interval {{drop_lo_k}} to {{drop_hi_k}}), from {{again_k}} to {{across_k}} over {{n_k}} brands, and its bar is 0.15.",
    "F": "H3 is falsified on question-by-question agreement: the drop on kappa is {{drop_k}} (95% interval {{drop_lo_k}} to {{drop_hi_k}}), from {{again_k}} to {{across_k}} over {{n_k}} brands, and its bar is 0.15.",
    "U": "H3 is undetermined on question-by-question agreement: the drop on kappa is {{drop_k}} (95% interval {{drop_lo_k}} to {{drop_hi_k}}), from {{again_k}} to {{across_k}} over {{n_k}} brands, and its bar is 0.15.",
}
R4 = {
    "C": "H4 is confirmed on the ratio, which more brands have than the score: the drop is {{drop_r}} (95% interval {{drop_lo_r}} to {{drop_hi_r}}), from {{again_r}} to {{across_r}} over {{n_r}} brands.",
    "S": "H4 ends in a small change on the ratio, which more brands have than the score: the drop is {{drop_r}} (95% interval {{drop_lo_r}} to {{drop_hi_r}}), from {{again_r}} to {{across_r}} over {{n_r}} brands.",
    "F": "H4 is falsified on the ratio, which more brands have than the score: the drop is {{drop_r}} (95% interval {{drop_lo_r}} to {{drop_hi_r}}), from {{again_r}} to {{across_r}} over {{n_r}} brands.",
    "U": "H4 is undetermined on the ratio, which more brands have than the score: the drop is {{drop_r}} (95% interval {{drop_lo_r}} to {{drop_hi_r}}), from {{again_r}} to {{across_r}} over {{n_r}} brands.",
}
R5 = {
    "C": "H5 is confirmed: the order by inclusion rate, which is how often a brand is named, carries over at {{across_i}} (95% interval {{across_lo_i}} to {{across_hi_i}}), at or above its bar of 0.70.",
    "M": "H5 is marginal: the order by inclusion rate, which is how often a brand is named, carries over at {{across_i}} (95% interval {{across_lo_i}} to {{across_hi_i}}), between its lines of 0.50 and 0.70.",
    "F": "H5 is falsified: the order by inclusion rate, which is how often a brand is named, carries over at {{across_i}} (95% interval {{across_lo_i}} to {{across_hi_i}}), below its line of 0.50.",
    "U": "H5 is undetermined, because too few brands enter it.",
}
R5B = "Asked again, the same models give the order by inclusion at {{again_i}}, so the change of models costs it {{drop_i}} (95% interval {{drop_lo_i}} to {{drop_hi_i}})."

# ---------------------------------------------------------------- 3.4 levels, 3.5 settings and length
LEVEL = {
    "up": "The newest models give higher scores. The mean signed change is {{pt_signed}} points (95% interval {{pt_signed_lo}} to {{pt_signed_hi}}).",
    "down": "The newest models give lower scores. The mean signed change is {{pt_signed}} points (95% interval {{pt_signed_lo}} to {{pt_signed_hi}}).",
    "flat": "There is no clear move in one direction. The mean signed change is {{pt_signed}} points (95% interval {{pt_signed_lo}} to {{pt_signed_hi}}).",
    "none": "Too few brands have every measure for a comparison of points.",
}
LEVEL2 = "A brand's score moves by {{pt_across}} points on average between the generations and by {{pt_again}} points when the same models are asked again. The difference is {{pt_more}} points (95% interval {{pt_more_lo}} to {{pt_more_hi}}). These figures rest on the brands of Table 5 and carry no verdict."
SETTINGS = {
    "lower": "On the ratio, the older models' single run of December 3, made with the earlier settings, agrees with single runs of the same models now at {{december_with_now}}, and single runs now agree with each other at {{now_with_now}} ({{set_n}} brands). The settings, or the weeks between, moved the order without any change of model.",
    "higher": "On the ratio, the older models' single run of December 3, made with the earlier settings, agrees with single runs of the same models now at {{december_with_now}}, and single runs now agree with each other at {{now_with_now}} ({{set_n}} brands). The earlier settings and the weeks between show no cost in order.",
    "alike": "On the ratio, the older models' single run of December 3, made with the earlier settings, agrees with single runs of the same models now at {{december_with_now}}, and single runs now agree with each other at {{now_with_now}} ({{set_n}} brands). The two are close, so the settings and the weeks between moved the order little.",
    "none": "The comparison with the older models' answers of December 3 could not be computed, because a model in the older seats has no answers from that day or too few brands have a value.",
}
LENGTH = {
    "longer": "The newest models name more listed brands per answer: {{len_new}} against {{len_old}}. By model the figures are {{len_all}}. A model that simply lists more brands can move the score's order without preferring other brands, so longer lists may be part of any drop.",
    "shorter": "The newest models name fewer listed brands per answer: {{len_new}} against {{len_old}}. By model the figures are {{len_all}}. A model that simply lists fewer brands can move the score's order without preferring other brands, so shorter lists may be part of any drop.",
    "alike": "The two generations name about as many listed brands per answer: {{len_new}} for the newest and {{len_old}} for the older models. By model the figures are {{len_all}}. The length of the lists is no likely explanation.",
}
PARTS = {
    "all": "In all {{parts_n}} rows below the first, the interval reads as it does in the test.",
    "some": "In {{parts_same}} of the {{parts_n}} rows below the first, the interval reads as it does in the test. It reads differently in the following: {{parts_differ}}. Such rows hold fewer brands or fewer models, and their intervals are wider.",
    "none": "In none of the {{parts_n}} rows below the first does the interval read as it does in the test, which makes the result fragile.",
}

# ---------------------------------------------------------------- 4 discussion
D1 = {
    "C": "Which models answer is part of what the score measures. Earlier comparisons could not say so, because the settings, the number of answers and the dates had changed together with the models. Here they did not. A brand's place on Consistency belongs to the set of models that produced it, and two places taken from two sets are not two readings of one thing.",
    "S": "The models matter, and they matter little. Changing all three moved the order of brands by an amount that asking again does not explain, and that amount is below the bar set in advance. For a reader who wants to know which brands stand higher, the order from the older models was a usable guide to the order from the newest ones.",
    "F": "For brands that are named often enough to have a score, three newer models put the brands in nearly the order that three older ones did, once both were asked in the same way. The study cannot say that nothing changed. It says that any loss of order is smaller than the bar set in advance, and that the same models asked twice also disagree.",
    "wide": "The study does not settle its main question. The data are compatible with a change of models that leaves the order alone and with one that costs 0.10 or more. This was the likely outcome for a modest effect, and the registration said so. The confound that motivated the study stays a stated limit of the earlier comparisons.",
    "noisy": "The main finding is about the instrument. Three models asked three times do not give a stable order of brands on this score, even within days. Before anybody asks whether a change of models moves the order, the order has to exist, and more answers per round would be needed for that.",
    "few": "The study does not settle its main question, because too few brands were named often enough in every round. That is itself informative about the reach of the score: it describes the brands that AI names often, and in this design few brands met that in all rounds.",
}
DK = {
    "both": "The loss shows on both measures. The models name brands about equally often in another pattern, and they do so in answer to other questions.",
    "score_only": "The loss shows on the score and not on kappa. By the reading fixed in the registration, the models traded places in how often they name a brand, while the agreement within questions held.",
    "kappa_only": "The score and kappa part ways here. By the reading fixed in the registration, the counts carried over and the questions behind them did not: the newer models name a brand about as evenly as the older ones, in answer to other questions. Anyone who uses the score as a sign of agreement should know this.",
    "neither": "Neither the score nor kappa lost order beyond the bar set for it. The counts carried over, and so did the questions behind them.",
    "open": "The registration fixed how the score and kappa are read together, and that reading needs a clear answer on both. One of them is undetermined, so it is not applied.",
}
DR = {
    "C": "The ratio behind the score had lost order in earlier comparisons, and the confounds left the cause open. The loss appears again here with the settings matched, on more brands than the score covers. The settings alone cannot explain it.",
    "S": "The ratio behind the score had lost order in earlier comparisons, and the confounds left the cause open. With the settings matched there is a loss again, and it is below the bar. Most of the earlier loss probably had other causes, among them the settings, the dates and the older models used.",
    "F": "The ratio behind the score had lost order in earlier comparisons, and the confounds left the cause open. With the settings matched, that loss is absent. The settings, the dates and the older models used are therefore more likely causes of it than the change of generation. This is an inference across studies, since no single study varied the settings alone.",
    "U": "The ratio behind the score had lost order in earlier comparisons, and the confounds left the cause open. Its test is undetermined here, so this study does not say where the earlier loss came from.",
}
OTHER = {
    "C": "Other explanations stay open. The older models are near the end of their service, and vendors do not say whether such a model is served as before. The newest models reason before they answer and the older ones mostly do not, which is part of the change and was not separated. At Google the change is also one from a small model to a large one.",
    "S": "Other explanations stay open for the change that was found. The older models are near the end of their service, and vendors do not say whether such a model is served as before. At Google the change is also one from a small model to a large one. The choice of 0.10 as the line for a small change is a judgment, fixed in advance on simulated data.",
    "F": "Other readings stay open. The score covers brands that are named often, and a change could sit among rarely named brands, which the score leaves out and the ratio and kappa partly cover. Three other models could behave in another way. The order may also hold because the questions and the fame of the brands are the same in both generations, which would say little about the models.",
    "wide": "Other explanations compete for whatever drop there is. The older models are near the end of their service, and vendors do not say whether such a model is served as before. At Google the change is also one from a small model to a large one.",
    "noisy": "Low repeat agreement can come from the brands as well as from the models. If most scored brands are named about equally often by every model, their scores are close together, and small accidents change the order.",
    "few": "Other explanations compete for the low count. The newest models may name other brands than the 112 on the lists, which were fixed in May 2026, and shorter answers leave less room for each brand.",
}
PRACT = {
    "C": "For practice, a series of Consistency scores should start again when the models behind it are replaced, and a report should name its models and its date beside each score. A brand that rises or falls across such a change has not been shown to have changed itself.",
    "S": "For practice, the order of brands on Consistency can be read across a change of models like this one with a small loss, and a new baseline is not needed for the order. The settings have to stay the same. The level of the score is a separate matter, and a difference in points between the two generations should not be read as a change in the brand.",
    "F": "For practice, the warning that a series of Consistency scores has to start again when the models are replaced is too strong for the order of brands, when the change is like this one and the settings stay the same. The level of the score is a separate matter, and a difference in points between the two generations should not be read as a change in the brand. A bridge, in which both sets are asked the same questions in the same days, remains the safe way to check.",
    "wide": "For practice, nothing new can be advised. The cautious habit is to name the models and the date beside each score, and to ask both sets of models the same questions in the same days before a series crosses a change.",
    "noisy": "For practice, nobody should order brands on this score from one round of three models and three answers a question. Averaging several rounds raises the agreement, and the four rounds of this study show how much one round can move.",
    "few": "For practice, nothing new can be advised about a change of models. A report should say for how many of its brands a score exists.",
}
CARRY = {
    ("C", "C"): "The loss is partial. Agreement across the change is still {{across_s}}, at or above the bar of the earlier tests, so the older order remains informative about the newer one.",
    ("S", "x"): "The order that carries over is still limited by how well the score agrees with itself, {{again_s}} in this study.",
    ("F", "x"): "The order that carries over is still limited by how well the score agrees with itself, {{again_s}} in this study.",
}
TRACK = {
    "C": " How often a brand is named kept its order across the change, at {{across_i}}, and it is the steadier number for tracking.",
    "M": " How often a brand is named kept its order across the change only in part, at {{across_i}}.",
    "F": " How often a brand is named did not keep its order across the change either, at {{across_i}}.",
    "U": "",
}
RESERVE = {
    "standin": "GPT-4o mini holds OpenAI's older seat, so the study compares the newest models with a smaller older one than planned.",
    "rounds": "The result rests on {{rounds}} rounds in place of four.",
    "silent": "A model that often names no listed brand lowers the counts of all brands at once. If that model belongs to one generation only, part of a drop may come from its silence and none of it from its preferences.",
    "cut": "Answers cut at the limit lose the brands that would have come last. If they belong to one generation only, part of a drop may come from the limit. Section 3.6 repeats the test without them.",
}
F1 = {
    "C": "The next step is to find what in the newer models moves the order. A comparison of neighboring versions from one vendor, or of one model with its reasoning turned down, would change one feature at a time. ",
    "S": "The next step is another set of models. A small change for these six says little about the next replacement, and a registered bridge at each one would build the record that is missing. ",
    "F": "The next step is another set of models. No change beyond the bar for these six says little about the next replacement, and a registered bridge at each one would build the record that is missing. ",
    "wide": "The next step is more rounds or more brands. In simulation, eight rounds in place of four raise the chance of confirming a drop of about 0.12 from 34% to 58%. After January 14, 2027 the older set can no longer include GPT-4o. ",
    "noisy": "The next step is to find how many answers a stable order needs, by adding rounds until two sets of them agree. ",
    "few": "The next step is a list of brands that the current models do name, fixed before the answers. ",
}
SHORT = ("The five tests are undetermined, because {why}. By the registered rule, no correlation is computed and no table of brands is published as a result. The answers that did arrive are in the public file. No other model was brought in, since the registration allows none.")
SHORT_WHY = {
    "seat": "{{empty_seats}} was left without a model that gave 90% of its answers under its own name ({{low_models}})",
    "rounds": "fewer than two rounds have a complete set of answers in every seat ({{low_models}})",
    "few": "too few brands have a score in every round for a correlation to be computed ({{n_s}})",
}
NOT_RUN = ("The study did not take place. {why} A comparison of the older and the newest models with the same settings was registered, and no study question was sent. At least one of the older models can no longer be asked, so the comparison cannot be made later with this set. No result of any kind exists, and nothing can be concluded from the study.")
NOT_RUN_WHY = {
    "served": "The check made on the day of the collection found that {seat} had no model that answers under its own name, and the registration allows no substitute from outside the panel.",
    "window": "The last day for sending requests, January 6, 2027, passed before the collection could start.",
}


def first(res):
    """The key of the first verdict: C, S, F, or the reason of an undetermined one."""
    v = res.h["H_Model_Change"]
    return res.why if v == "UNDETERMINED" else v[0]


def first_public(res):
    """The same for the report and the site. The registration puts a low repeat agreement first, whatever else is said, so an
    undetermined result with one is told as noise."""
    a = first(res)
    return "noisy" if a == "wide" and res.low_again else a


def together(res):
    s, k = res.h["H_Model_Change"], res.h["H_Model_Change_Item"]
    if "UNDETERMINED" in (s, k):
        return "open"
    a, b = s != "FALSIFIED", k != "FALSIFIED"
    return "both" if a and b else "score_only" if a else "kappa_only" if b else "neither"


def short_why(res):
    return "few" if res.why == "few" else "seat" if res.gone else "rounds"


def warn(res):
    return "both" if res.silent and res.cut else "silent" if res.silent else "cut" if res.cut else ""


def blocks(res):
    a = first(res)
    k, r, c, i = (res.h[t][0] for t in ("H_Model_Change_Item", "H_Model_Change_Ratio", "H_Carry", "H_Inclusion_Carry"))
    d = res.prov["drop_s"]["value"]
    n, differ = res.prov["parts_n"]["value"], len(res.differ)
    head = NOISY_FIRST if res.low_again and a != "few" else ""
    return {
        "FOUR": "Four rounds" if res.n_rounds == 4 else "{{rounds}} complete rounds".replace("{{rounds}}", res.val["rounds"].capitalize()),
        "A_NOISY": A_NOISY if res.low_again and a != "few" else "", "A1": A1[a], "A_K": A_K[k], "A_LEVEL": A_LEVEL[res.level], "A_USE": A_USE[a], "A_WARN": A_WARN[warn(res)],
        "SERVED": SERVED[res.prov["other_model"]["value"] == 0], "SEAT": SEAT[res.standin], "ROUNDS": ROUNDS[res.n_rounds == 4], "SILENT": SILENT[bool(res.silent)], "CUT": CUT[bool(res.cut)],
        "R1": head + R1[a], "MODEST": MODEST if a == "wide" and 0.05 <= d <= 0.20 else NEGATIVE if d < 0 else "", "SIDES": SIDES, "ALWAYS": ALWAYS if res.prov["c_six"]["value"] > res.prov["c_score"]["value"] else "", "QUESTIONS": QUESTIONS[res.q_zero], "NULL": NULL[res.null_above],
        "R2": R2[c], "R3": R3[k], "R4": R4[r], "R5": R5[i] + (" " + R5B if i != "U" else ""),
        "LEVEL": LEVEL[res.level] + (" " + LEVEL2 if res.level != "none" else ""), "SETTINGS": SETTINGS[res.settings], "LENGTH": LENGTH[res.length],
        "PARTS": PARTS["all" if not differ else "none" if differ == n else "some"],
        "D1": D1[a], "DK": DK[together(res)], "DR": DR[r], "OTHER": OTHER[a], "PRACT": PRACT[a] + TRACK[i], "F1": F1[a],
        "CARRY": CARRY.get((a, "C" if a == "C" and c == "C" else "x"), ""),
        "RESERVE": " ".join(RESERVE[q] for q, on in (("standin", res.standin), ("rounds", res.n_rounds < 4), ("silent", res.silent), ("cut", res.cut)) if on),
    }
