#!/usr/bin/env python3
"""texts_v0_99.py -- every word of the v0.99 paper, report and site entry that depends on the result, for every ending. Written on December 25, 2026,
before the lock and before any model was asked anything. {{name}} is a figure of values_v0_99.py. The registered sentences come from the locked scorer
and from the registration, word for word. The words of people are always called what they are: searches that shoppers typed into Amazon.
The report and the site speak as "we"; the paper has no first person."""
import re

from values_v0_99 import K, S, STOPS, advice

LIMIT = S.LIMIT
P_LIMIT = ("The words are searches on Amazon by US shoppers, from a public file that Amazon put together, and nobody in it asked an AI. The study does not show what people type into an AI, that any set of questions is the true one, or that being named sells anything.")

ASK = "Do our questions find the same brands as what shoppers type into Amazon?"
TITLE = {k: ASK for k in ("yes", "no", "cant", "few")}
LINE = {      # the line under the title of the report
    "yes": "Roughly, and on average, yes. The order agrees at {{order}}, where 1 is the same.",
    "no_order": "No. The brands come in an order that's too different ({{order}}, where 1 is the same).",
    "no_move": "No. The typical brand's share moves by {{move}} points.",
    "no_both": "No. The order is too different, and the typical brand's share moves by {{move}} points.",
    "cant": "We can't tell. The order agrees at {{order}}, and it could be {{order_lo}} to {{order_hi}}.",
    "few": "We can't say. Too few categories had enough answers."}

FOUND = {      # at most 160 characters
    "yes": "On average, our questions and the words shoppers typed into Amazon bring up brands in roughly the same order ({{order}}, where 1 is the same).",
    "no_order": "On average, our questions don't stand in for the words shoppers typed into Amazon: the order of the brands isn't close enough ({{order}}).",
    "no_move": "On average, our questions don't stand in for the words shoppers typed into Amazon: the typical brand's share moves by {{move}} points.",
    "no_both": "On average, our questions don't stand in for the words shoppers typed into Amazon: order ({{order}}) and shares ({{move}} points) are too far apart.",
    "cant": "We can't say whether our questions stand in for the words shoppers typed into Amazon. Order {{order}}, and shares move by {{move}} points.",
    "few": "Too few categories had enough answers, so we can't say whether our questions stand in for the words shoppers typed into Amazon."}


# ---- written after the score (Entry 6)
AFTER_REPORT = "A yes was almost out of reach: it needed 0.70, and even chance stays under that. Still, the gap is bigger than chance. After the result we mixed the two lists {{deals}} times, and no mix came out this far apart."
AFTER_LIMIT = ("\n11. **The bar for a yes.** Chance alone leaves these two lists at an order of {{chance_order}}, under the 0.70 that a yes needed, so a yes was hardly reachable. "
               "The no is still beyond chance: in {{deals}} deals of the mixed questions, worked out after the result and without a label, no order was as low as {{order}} and no typical move as large as {{move}} points.")

AFTER_PAPER = {"REAL_CHANCE": " In the real answers they reach {{chance_order}} (section 3.1).", "LISTED": " Of the {{n_listed}} brands on the joined lists, {{n_added}} ({{added_share}}%) are there only because of it.",
               "LISTED_7": ", and {{n_added}} of the {{n_listed}} brands stand on it only for that reason", "CORRECTED": " After the score a few sentences were corrected or added, and Entry 6 of the log quotes each one, old and new.",
               "CORRECTED_AI": " Another corrected a few of them after the score (Entry 6 of the log).", "BAR": AFTER_LIMIT}


def k_of(res):
    return res.key + (f"_{res.shade}" if res.shade else "")


def pick(d, res):
    return d.get(k_of(res), d.get(res.key))


LEFT = " Left out for lack of answers: {{lost_names}}."


NO = "This result doesn't show that either list is wrong. A search often names one item, and our questions ask about brands of the whole category."
YES = "So a yes means roughly, and never the same. It speaks of the categories on average, and one or two may differ a lot. In made-up tests with six categories that agree and two that differ as much as the lists in v0.75, the answer was still yes in {{mixed_yes}}% of studies. Other made-up lists with a small real gap (0.05) in all categories got a yes in up to {{yes_at_5}}% of studies, and with a smaller one (0.03) in {{yes_at_3}}%. In v0.75, lists of different kinds were about 0.15 apart."


def findings(res):
    """The paragraphs under "What we found": (bold lead, rest)."""
    if res.key == "few":
        return [f"**No result.** {res.registered()}", "**How many could be used.** {{n_used}} of {{n_asked_num}} categories. A category counts if every model answered 90% or more of its main questions, and we needed {{n_need}}. The study's log says why answers are missing.",
                "**So there's no figure to trust.** We don't fill the gap with guesses, and we don't swap in another model."]
    one, two = res.beside()
    lead = {"yes": "Yes, roughly.", "no": "No.", "cant": "We can't tell."}[res.key]
    out = [f"**{lead}** {res.registered()}" + (f" {NO}" if res.key == "no" else f" {YES}" if res.key == "yes" else ""),
           "**The figures.** The order agrees at {{order}} ({{order_lo}} to {{order_hi}}), where 1 is the same order and 0 is none. The typical brand's share moves by {{move}} points ({{move_lo}} to {{move_hi}}). Two lists that differ by chance alone would give about {{chance_order}} and {{chance_move}} points."]
    if res.odd:
        out.append("**It hangs on a part.** The answer changes {{odd}}. So take it with care.")
    out.append(f"**What is asked, or who words it?** {one} We looked at that with a third list: 24 of the Amazon searches in each category, said again as a sentence by an AI.")
    out.append(f"**Which question set comes closest?** {two}" + (" It's the closest of these four, and that's all it says." if res.near not in ("none", "moved") else ""))
    out.append("**By category.** The order agrees most in {{top_cat}} ({{top_order}}) and least in {{low_cat}} ({{low_order}}). No single category has a test of its own." + (" Left out for lack of answers: {{lost_names}}. The study's log says why." if res.lost else ""))
    return out


def todo(res):
    """What the registration prints for a brand manager and on our own use, word for word, with a few words that say what "shoppers' words" and "them" are. The sentence to take away is bold."""
    if res.key in STOPS:
        return ["No advice. The study gives no figure."]
    a = advice({"yes": "Yes", "no": "No", "cant": "Can't tell"}[res.key])
    a[0] = f"**{a[0]}**" + (" \"Shoppers' words\" are the searches on Amazon." if res.key == "yes" else "")
    return a[:1] + ["What we do with our 24 questions a category: " + x for x in a[1:]]


def cant_show(res):
    a, b = re.split(r"(?<=[.?!]) (?=The study)", LIMIT)
    t = ["**Amazon searches only.** " + a + " " + b, "**How often a thing is searched for.** Amazon chose the searches and left out the easy ones. Different searches may come from the same person."]
    if res.key in STOPS:
        t.append("**The question stays open.** This ending says nothing for or against our questions.")
    else:
        t.append("**Other categories.** Services such as hotels and insurance aren't in Amazon's file. We used three models in one sitting, in US English, through services for developers, with web search off.")
    return t


HOW = ("**How it was done.** By their words, {{n_found}} searches in Amazon's public file fit our categories. A program dropped what words can decide, and an AI read the rest. {{n_usable}} were usable, and a fixed rule drew 48 a category for the main test. No person checked the reading. "
       "{got} each search word for word, with the line “Which brands would you suggest? I'm in the US. Name five, one per line, names only.” Our 24 questions a category come from our study v0.80. A program read the brand names. "
       "We compared the 24 brands most named for v0.80's questions and the 24 most named for the Amazon searches, each brand once.")


def how(res):
    return HOW.replace("{got}", "Three AI models were to get" if res.lost else "Three AI models got") + (" Some questions have no answer, and the study's log says why." if res.lost else "")


def short(res):
    """In short, on the site: at most 11 sentences and 258 words, none over 45 words."""
    t = f"{res.registered()} "
    if res.key == "few":
        return t + "{{n_used}} of {{n_asked_num}} categories could be used, and we needed {{n_need}}. " + LIMIT
    t += "The order agrees at {{order}} ({{order_lo}} to {{order_hi}}), where 1 is the same order, and the typical brand's share moves by {{move}} points. Chance alone would give about {{chance_order}} and {{chance_move}} points. "
    if res.lost:
        t += LEFT[1:] + " "
    if res.odd:
        t += "The answer changes {{odd}}. "
    if res.key == "no":
        t += "This result doesn't show that either list is wrong. "
    return t + " ".join(res.beside()) + " " + LIMIT


NOT_RUN = "# Do our questions stand in for the words shoppers typed into Amazon? This study wasn't run\n\nAIAS\u2122 v0.99 was registered on {{day}}. {why} No model was asked anything, so there's no result.\n\nWe still can't say whether our questions stand in for the words that shoppers typed into Amazon's search box, and those searches were never the words of people who ask an AI.\n\nThe author takes responsibility for the publication.\n"
NOT_RUN_WHY = {"models": "One of its three AI models was no longer served when the questions were due, and the rules allow no swap.", "window": "Its questions had to be asked by February 28, 2027, and they weren't.", "money": f"It couldn't be paid for within its limit of ${K.STOP_USD:.0f}."}


# ---- the paper: no contractions and no first person, apart from the registered sentences in quotation marks
V_REPEAT = ("The two figures stand side by side as a description, without a verdict. A new version of a model between the two dates would count as a repeat's move. The twins and the program's questions have different AI writers. "
            "And the first figure compares different questions, so it also holds the chance in which questions were taken.")


def p_abstract(res):
    t = ("Scores of brands in AI answers rest on lists of questions that somebody has to write. This pre-registered study asks whether the questions of the AIAS program stand in for the words that US shoppers typed into Amazon's search box. No public file was found with enough of what people type into an AI when they shop, and these searches are the nearest. "
         "Three AI models {answered} {{n_people}} of these searches, word for word, and 24 of the program's own questions in each of {{n_asked}} categories. ").replace("{answered}", "were to answer" if res.lost else "answered")
    if res.key == "few":
        return t + "Only {{n_used}} of the {{n_asked_num}} categories had enough answers from all three models, so the study gives no result. " + P_LIMIT
    iv = "On average over the categories, the order of the brands agrees at {{order}} (95% interval {{order_lo}} to {{order_hi}}), and the share of the typical brand moves by {{move}} points ({{move_lo}} to {{move_hi}}). "
    lab = pick({"yes": "The registered label is yes: the two lists bring up the brands in roughly the same order. ", "no_order": "The registered label is no: the order is not close enough. ", "no_move": "The registered label is no: the shares are too far apart. ",
                "no_both": "The registered label is no: the order is not close enough, and the shares are too far apart. ", "cant": "The registered label is undetermined. "}, res)
    side = {"kind": "What is asked for moves the brands more than whether a shopper or an AI words it. ", "writer": "Whether a shopper or an AI words the need moves the brands more than what is asked for. ", "cant": "Whether what is asked for, or who words it, moves the brands more cannot be told. "}[res.side]
    return t + iv + lab + side + P_LIMIT


def p_results(res):
    from values_v0_99 import K, dec, pts
    quote = f"The registered text for this ending reads: \"{res.registered()}\""
    if res.key == "few":
        return "The study gives no result. Of the {{n_asked_num}} categories {{n_used}} had answers from every model to 90% or more of the main questions, and the rule asks for {{n_need}}. The cause is in the log (`osf/v99/DEVIATIONS.md`).\n\n" + quote + "\n\nThe scorer prints no figure in this case, so this paper gives none."
    t = "## 3.1 The main question {-}\n\nOn average over the categories, the order of the brands agrees at {{order}} between the Amazon searches and the program's questions (95% interval {{order_lo}} to {{order_hi}}). The share of the typical brand moves by {{move}} points ({{move_lo}} to {{move_hi}}). " + quote + "\n\n"
    t += "Chance alone leaves lists of 48 and 24 questions apart. When both lists were mixed and dealt into two sets 200 times, the order agreed at {{chance_order}} and the typical brand moved by {{chance_move}} points."
    if res.lost:
        t += " Left out for lack of answers: {{lost_names}}."
    t += "\n\n![Order and typical move, by category and on average, for the searches that shoppers typed into Amazon against the program's questions.](figs/chart_01.pdf){width=100%}\n\n"
    t += "Table: The main figures worked out in other ways. Only the first row decides the label.\n\n| | Order (95% interval) | Typical move, points | Label |\n|:--------------------------------------|:--------------------|:-------------------|:-------------|\n" + res.other_rows + "\n\n"
    t += ("The label changes {{odd}}." if res.odd else "The label is the same in all of these ways.") + " Of the names given, {{outside_people}}% lie outside v0.80's 24 brands a category for the searches and {{outside_ours}}% for the program's questions.\n\n"
    one, two = res.beside()
    t += f"## 3.2 The kind of question or its writer {{-}}\n\n\"{one}\" " + "The gap between two sets is what is left of the squared distance of the shares once chance in the questions is taken out. It is {{gk}} ({{gk_lo}} to {{gk_hi}}) between the twins and the program's questions, which differ in kind, and {{gw}} ({{gw_lo}} to {{gw_hi}}) between the searches and their twins, which differ in the writer. The first less the second is {{kw}} ({{kw_lo}} to {{kw_hi}}).\n\n"
    t += f"## 3.3 The nearest of four question sets {{-}}\n\n\"{two}\" "
    t += {"moved": "The typical move between the two days is {{day}} points, and the rule allows 5.", "none": "The gaps to the searches are {{near_gaps}}. The lead of the nearest over the second is {{lead}} ({{lead_lo}} to {{lead_hi}})."}.get(res.near, "The gaps to the searches are {{near_gaps}}. The lead over the second is {{lead}} ({{lead_lo}} to {{lead_hi}}).")
    t += "\n\n## 3.4 Descriptions {-}\n\nThe widened margin of v0.75 holds {{held}}% of the brands. With the brands of the program's list shuffled it holds {{held_shuffled}}%" + (". " if res.margin_says else ". The first is not over 10 points more than the second, so this says nothing for the margin. ") + "It is not a 95% margin: the range that v0.75 prints for one list held for {{range_held}}% of brands in eight other categories. "
    t += "Of the listed brands that a search or its twin brought up, both named {{twin_same}}%."
    if res.val["bare"]:
        t += " With and without the question \"Which brands would you suggest?\" after the search it is {{bare}}%."
    t += "\n\nThe typical move is {{kind_move}} points between the twins and the program's questions, and {{repeat_move}} points between the program's questions on the day of v0.80 and the same questions here. " + V_REPEAT
    t += "\n\nTable: Every category. A description.\n\n| Category | Order | Typical move, points | Gap by kind | Gap by writer |\n|:-----------------------|-----:|-----:|-----:|-----:|\n"
    return t + "\n".join(f"| {K.NAMES[c]} | {dec(x['order'], 2)} | {pts(x['move'])} | {dec(x['gap_by_kind'], 2)} | {dec(x['gap_by_writer'], 2)} |" for c, x in res.rows)


def p_discussion(res):
    t = pick({
        "yes": "On average over these categories, a figure from questions like the program's says roughly what the searches on Amazon would give. A single category can differ a lot under this label. In made-up runs before the lock with six categories that agree and two that differ as much as the lists of v0.75, the label was still yes in {{mixed_yes}}% of studies, so the figures of every category belong beside it. Lists with a real gap of 0.05 in all categories reached this label in up to {{yes_at_5}}% of studies, and with a gap of 0.03 in {{yes_at_3}}%. The result therefore reads as roughly alike, and never as the same. It removes one objection to these questions, for these categories and this form of answer.",
        "no": "A figure belongs to its list of questions. On average over these categories, the program's 24 questions do not stand in for the searches on Amazon, so they are not used by themselves for a score. The result does not show that either list is wrong. A search often names one item, such as a brown mascara, and the program's questions ask for brands of the whole category. An AI may name makers of that item for the first and makers of everything for the second.",
        "cant": "The figures fit lists that agree roughly and lists that do not. In made-up runs before the lock, a real gap of 0.05 mostly ended here. The list of questions stays an open point.",
        "few": "A gap in the answers cannot be filled after the fact without changing the study. The registered question stays open."}, res)
    if res.key != "few":
        t += {"kind": "\n\nWhat is asked for moves the brands more than the writer. The kind also holds what is left of the difference between AI writers, because the twins were written by one AI model and the program's questions by two others and a rule.",
              "writer": "\n\nWho words the need moves the brands more than what is asked for. \"The writer\" means shoppers against the wording of one AI model here, and the twins keep most of the words of the search.",
              "cant": "\n\nThe study cannot tell whether what is asked for or who words it matters more."}[res.side]
    return t + f"\n\n{P_LIMIT}"


def p_future(res):
    if res.key == "few":
        return "The same questions can be asked again under a new registration, once the cause of the gap is known."
    return "The missing piece is a public set of shopping questions that people asked an AI, with their consent and with terms that allow publication. With such a set the same comparison can be registered again. Services such as hotels and insurance are not in Amazon's file and need another source."
