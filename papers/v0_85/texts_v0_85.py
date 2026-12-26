"""The paper's text for every ending of v0.85, written on December 25, 2026, before any answer of the study existed. Academic register.

blocks(res) picks the blocks that fit the scorer's file, so nobody chooses words after seeing numbers. {{key}} is a printed value of values_v0_85.py.
C, F and U stand for confirmed, falsified and undetermined, X for a study with too few usable answers. The sentences fixed in section 6 of the registration
come from the registration itself (res.reg) and stand in quotation marks."""

CAUSE = "A model that only knows what each brand sells or is known for would give this result too. A gain may therefore mean no more than that, and it says nothing about the line or its advertising."

ABSTRACT = {
    "C": "The test is confirmed. A brand is recommended in {{own}} of answers to its own idea and in {{other}} of answers to the ideas of other brands in its category. The difference, called the lift, is {{lift}} points with a 95% interval of {{lift_ci}}, and the bar fixed in advance was 10. " + CAUSE,
    "F": "The test is falsified. A brand is recommended in {{own}} of answers to its own idea and in {{other}} of answers to the ideas of other brands in its category. The difference, called the lift, is {{lift}} points with a 95% interval of {{lift_ci}}. All of it lies under the bar of 10 fixed in advance.",
    "U": "The result is undetermined. A brand is recommended in {{own}} of answers to its own idea and in {{other}} of answers to the ideas of other brands in its category. The difference, called the lift, is {{lift}} points with a 95% interval of {{lift_ci}}, and the bar fixed in advance was 10. Even a clear gain could have meant only that a model knows what each brand sells.",
    "X": "The study cannot answer its question, because {{bad_model}} gave too few usable answers. By a rule fixed in advance the result is undetermined, and no figure on the question is interpreted.",
}
A_SPLIT = "The average hides a split. The middle line has a lift of {{median}}, and {{n_nogain}} of the 77 lines have a lift of zero or less."
A_KNOWN = {True: "The models give the right brand for nearly every line that they are shown, so knowing a line does not separate one brand from another.",
           False: "Shown the line itself, the models give its brand in at least 90% of answers for {{known}} of the 77 lines."}
A_JOBS = {"C": "", "F": "A model can know a line and still give its brand less than ten points more on the line's idea, as with {{n_known_low}} of the 77 lines.", "U": "", "X": ""}

# ---------------------------------------------------------------- 3.1
GOT = {True: "The models answered {{n_answers}} of the 1,704 calls ({{got}}). Another {{n_missing}} stayed without an answer after the repeats.", False: "The models answered all 1,704 calls. A call that failed was sent again."}
NOBRAND = {True: "Each of the {{buyers}} answers to buyers' questions names a brand.", False: "Of the {{buyers}} answers to buyers' questions, {{nobrand}} name no brand ({{nobrand_by}}). They count as not naming the owner."}
FAULT = {
    "answers": "{{bad_model}} answered {{bad_n}} of its {{bad_of}} questions ({{bad_pct}}). The registration asks for at least 90% from every model.",
    "brands": "{{bad_model}} gave a brand in {{bad_n}} of its {{bad_of}} answers to buyers' questions ({{bad_pct}}). The registration asks for at least 80% from every model.",
}
FAULT_END = "The label is therefore undetermined, whatever the figures are. The scorer also works out the figures from the answers that did arrive. They are in the public file of results, and this paper does not interpret them, because a model that answers only some questions may favor some brands."

# ---------------------------------------------------------------- 3.2
MAIN = {
    "C": "The test is confirmed. On its own idea a brand is recommended in {{own}} of answers, and on the ideas of the other brands in its category in {{other}}. The lift is {{lift}} points, with a 95% interval of {{lift_ci}}. It reaches the bar of 10 points, and the whole interval is above zero.",
    "F": "The test is falsified. On its own idea a brand is recommended in {{own}} of answers, and on the ideas of the other brands in its category in {{other}}. The lift is {{lift}} points, with a 95% interval of {{lift_ci}}. The whole interval is under the bar of 10 points.",
    "U": "The result is undetermined. On its own idea a brand is recommended in {{own}} of answers, and on the ideas of the other brands in its category in {{other}}. The lift is {{lift}} points, with a 95% interval of {{lift_ci}}. {{>open}}",
}
OPEN = {
    "over": "The figure reaches the bar of 10 points, and the interval includes zero. The categories differ too much for a yes.",
    "between": "The interval lies above zero and includes the bar of 10 points. There is a gain on average, and its size is open.",
    "wide": "The interval includes both zero and the bar of 10 points, so neither a gain of that size nor its absence can be ruled out.",
}
FIXED = "In the words fixed before the collection: \"{main}\""
BELOW = "The whole interval is below zero. A brand is therefore named somewhat less often on its own idea than on the ideas of others."
SPREAD = "The middle line has a lift of {{median}}. The lift is 25 points or more for {{n25}} of the 77 lines and zero or less for {{n_nogain}}. For {{n_first}} of the 77 lines the owner is the brand named most on the line's idea, alone or level with another."
FEW = "The middle line stays under the bar, so fewer than half of the lines reach it. The registration had warned of this case. A strong link in one brand of five was enough for a confirmation in 72% of its made-up studies."

# ---------------------------------------------------------------- 3.3
PARTS = "With all categories weighing the same the lift is {{equal}} points. It is largest in {{top}} ({{top_lift}} points) and smallest in {{bottom}} ({{bottom_lift}}). No category was tested by itself. By model it is {{by_model}}. The first rewording of a line gives {{idea_a}} points and the second {{idea_b}}."
REST = "Without cars and fast food, which hold 42 of the 77 lines, the lift is {{rest}} points ({{rest_ci}}), and the rule would call it {{rest_label}}."
ODD = {True: "The label depends on the choice of categories. It changes {{odd}}.", False: "The label stays the same whichever category is left out, and also without cars and fast food together."}
LOW = {True: "{{low}} would be on the other side of the bar.", False: "Every model by itself is on the same side of the bar as the average."}

# ---------------------------------------------------------------- 3.4 to 3.6
QUOTE = "The registered sentence reads: \"{0}\""
LEADER = "In {{n_no}} of the 77 lines the owner is not the most named brand of its category. On the ideas of these lines the owner is recommended in {{no_own}} of answers and the most named brand in {{no_leader}}. The most named brand less the owner is {{gap}} points ({{gap_ci}})."
OUTSIDE = "A star marks a brand that is not on the study's list."
CHECK = "The lift is {{yes}} points for the 36 claims that can be checked and {{mood}} for the 41 moods, attitudes and boasts. The difference is {{diff}} points ({{diff_ci}})."
CHECK_READ = {
    ("C", "CHECKABLE CLAIMS LEAD MORE"): "This pattern fits a model that knows what the companies are like and has learned nothing from their lines.",
    ("C", "MOODS LEAD MORE"): "A model that knows only facts about products and prices would not give this pattern. One that also knows the mood of each brand would, and so would one that notices the famous line behind the other words.",
    ("C", "CAN'T TELL"): "This comparison would have helped to recognize a model that only knows facts about the companies. It gives no help here.",
}
PEOPLE = "The rank correlation between how well people know a line and its lift is {{link}} ({{link_ci}}). It is taken inside the categories with the brand's usual naming rate held, and it could run from -1 to 1."
REVERSE = "The rule has no label for a link in the other direction, and here the whole interval is below zero. The registered words hide this. If anything, the ideas of better known lines lead to their brand less."
SIDE_CARE = "These three readings are further tests, and they err more often than the main one. With no true link, the made-up studies still called better known lines ahead in up to 8% of cases and one kind of claim ahead in up to 4%. A clear result here is a lead for another study."

# ---------------------------------------------------------------- 3.7
SHOWN = "Shown the line itself, the models name its owner in {{fame}} of answers on average. Of the answers that name any brand, {{unique}} name the owner and no other. The owner is given in at least 90% of answers for {{known}} of the 77 lines."
KNOWN_NO = "Knowing a line is a different matter from recommending its brand. Of these {{known}} lines, {{n_known_low}} have a lift under ten points."
KNOWN_YES = "None of these lines has a lift under ten points."
FAME_FREE = " Without that it is 0.46 (0.25 to 0.63)."      # after publication (log, Entry 5): papers/v0_85/posthoc_fame_v0_85.json
SHOWN_REST = "For the 13 other assets the owner is named in {{fame_other}}. The eight made-up lines are given to some brand in {{made}} of answers and to the most named brand of the category in {{made_lead}}. People's scores and the models' knowledge of a line have a rank correlation of {{fame_link}} ({{fame_link_ci}}) inside the categories, with the brand's usual naming rate held.{0} This figure carries no label."

# ---------------------------------------------------------------- 3.8, after the result (Entry 4)
POST = """## 3.8 A check made after the result

This check is not in the registration. The list of spellings counts some hotel names with their owner, such as Hampton with Hilton, and leaves others out. Before the score no name was added to it. Kimpton was recommended four times, Six Senses twice, and Westin and Miraval once each, and all four count as brands outside the list. If Kimpton and Six Senses are counted with IHG, Westin with Marriott and Miraval with Hyatt, no label changes. The lift is {{post_lift}} points ({{post_ci}}), and in hotels it is {{post_hotels}} points where the table gives {{hotels}}. With Kimpton and Westin alone the lift is {{post_few_lift}} points ({{post_few_ci}}) and {{post_few_hotels}} in hotels, and Marriott alone is then named most on the idea of Hyatt's line. Four Volkswagen models were also left as other names. They stand in one answer that names Volkswagen as well, so they touch no lift."""

# ---------------------------------------------------------------- 4 discussion
D1 = {
    "C": "On average, buyers' words that carry the idea of a line lead these models to the brand more often than other ideas do. The simplest reading is also the least flattering one for advertising. The models have read a great deal about these companies, and a buyer who asks for low fares and no hidden costs describes an airline as well as a slogan. The study was built to exclude fame, a habit of naming the leader, and slogans known word for word. It was not built to exclude knowledge of what a brand sells or is known for, and no figure in it can do so.",
    "F": "On average, buyers' words that carry the idea of a line bring its brand up by less than ten points, if at all. A general habit of naming a brand, or of not naming it, is removed here, because each brand is compared with itself. A brand that is known for a line has therefore no assurance that these models recommend it for what the line says.",
    "U": "The study cannot say whether the idea of a line leads these models to its brand by ten points or more. A result of this kind is open in both directions. It is no evidence that lines do nothing on AI, and it gives no ground for planning on them. The answers by line describe where the owner or a rival was named, and single lines rest on at most 12 answers.",
    "X": "The study leaves its question where it was. A second collection with the same questions would be a new study with its own registration.",
}
D2 = {
    "C": "The readings beside the label cannot settle this. Even if moods led to their brand as much as facts do, a model could know the mood of a brand from articles, reviews or the products themselves. To show an effect of the line would take a brand that changes its line while the company stays the same, or models trained before and after a campaign.",
    "F": "The bar matters for this reading. A made-up model that knows only fame recommends most of these brands in about one answer of twenty, and measured against that a gain under ten points can still be large. The result therefore says that the gain is under ten points and never that it is zero.",
    "U": "A clear gain would have left a further question open. A model that only knows what each brand sells or is known for would also give one. A larger study of the same kind could narrow the interval and could not remove that explanation.",
    "X": "Partial answers can favor the brands that a model likes to name, and the rule against them was fixed in advance.",
}
D3 = "Romaniuk (n.d.) advises against choosing a brand asset for its meaning, since meaning is shared with competitors. The present test is about meaning by design. {{>romaniuk}}"
ROMANIUK = {
    "C": "It shows that the meaning of a line can point to its brand in these models. It does not show that a line with such a meaning is a better asset among people.",
    "F": "Its result does not test that advice. A line that brings up its brand among people does its work whatever it says.",
    "U": "Its open result neither supports nor weakens that advice.",
}
PRACTICE = "For practice, the reading follows the one that the registration fixed in advance. {0}"
PRACTICE_WORDS = {
    "C": "The models already connect the brand with what its line says, from whatever source. That is no reason to credit the line or to spend more on it.",
    "F": "Asking for what the line says brings the brand up little or no more often, even where the model can recite the line. To be known for a line and to be recommended for what it says are two different tasks.",
    "U": "A brand should not plan on either answer.",
}
PRACTICE_ROW = "The table in the appendix shows who is recommended on each idea, which is where a rival collects the credit."


def blocks(res):
    h, reg = res.h, res.reg
    fixed = {"C": reg["C"] + " " + reg["PASS"], "F": reg["F"] + (" " + reg["SMALL"] if h == "F" and res.above else ""), "U": reg["U"], "X": reg["X"]}[h]
    b = {"a_result": ABSTRACT[h], "a_jobs": A_JOBS[h] if h == "F" and int(res.val["n_known_low"]) else "", "a_split": A_SPLIT if h == "C" and res.few else "", "a_known": "" if h == "X" else A_KNOWN[res.known], "answers": GOT[res.missing] + " " + NOBRAND[res.val["nobrand"] == "0"], "fixed": FIXED.format(main=fixed), "d1": D1[h], "d2": D2[h], "limit": "\"" + reg["LIMIT"] + "\""}
    if h == "X":
        return {**b, "fault": FAULT[res.fault], "fault_end": FAULT_END}
    lift = res.v["lift"]
    side = {k: QUOTE.format(reg[k + ":" + res.v[k]]) for k in ("leader", "checkable", "link")}
    return {**b, "main": MAIN[h], "open": "" if h != "U" else OPEN["between" if lift[1] > 0 else "over" if round(lift[0], 9) >= .10 else "wide"], "below": BELOW if res.below else "",
            "spread": SPREAD, "few": FEW if res.few else "", "parts": PARTS, "rest": REST, "odd": ODD[bool(res.odd)], "low": LOW[bool(res.low)],
            "leader": LEADER, "leader_says": side["leader"], "outside": OUTSIDE if res.outside else "", "check": CHECK, "check_says": side["checkable"], "check_read": CHECK_READ.get((h, res.v["checkable"]), ""),
            "people": PEOPLE, "people_says": side["link"], "reverse": REVERSE if res.reverse else "", "side_care": SIDE_CARE,
            "shown": SHOWN, "known_no": "" if not int(res.val["known"]) else KNOWN_NO if int(res.val["n_known_low"]) else KNOWN_YES, "post": POST if res.post else "", "known_all": QUOTE.format(reg["KNOWN"]) if res.known else "", "shown_rest": SHOWN_REST.replace("{0}", "" if res.madeup else FAME_FREE),
            "d3": D3, "romaniuk": ROMANIUK[h], "practice": PRACTICE.format(PRACTICE_WORDS[h]), "practice_row": PRACTICE_ROW}
