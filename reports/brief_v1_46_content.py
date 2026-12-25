"""The brief for brand managers (TS-BR-v1.46-r1) in words, for every ending of v1.46, written on December 25, 2026, before the study was scored. Managerial register,
contractions, we as the speaker, the employer never named. text(res) picks what fits the scorer's file. {{key}} is a value of values_v1_46.py. The sentences fixed in section 7
of the registration come from the registration itself (res.reg), word for word. No other advice is given."""
import texts_v1_46 as P
import values_v1_46 as V

CODE = "TS-BR-v1.46-r1"
SUBJECT = "Brief: does a brand's share of mentions move less than its share of answers when other questions are asked (AIAS v1.46)."
WORDS = ("AI answers", "share of mentions", "share of voice")
KICKER, KICKER_2, KICKER_3 = "BRIEF · HOW TO COUNT A BRAND", "WHAT WE FOUND AND WHAT IT MEANS", "THE CATEGORIES, ONE BY ONE"
TITLE = {
    "C": "With other questions, share of mentions moves less than share of answers",
    "F": "Share of mentions doesn't steady an AI score by the 10% we asked for",
    "U": "Is share of mentions a steadier AI score? Our test says neither yes nor no",
    "X": "Is share of mentions a steadier AI score? This study can't say",
}
OPENING = "When other questions are asked, a brand's share of AI answers moves. There's another way to count, share of mentions: the brand's part of all the mentions that listed brands get. Does it move less? "
STAND = {
    "C": OPENING + "In these answers it does, compared with how far apart brands stand.",
    "F": OPENING + "It doesn't move 10% less, and that was our bar.",
    "U": OPENING + "The answers meet neither our rule for a yes nor our rule for a no.",
    "X": OPENING + "Too few categories had enough brands, so our test can't say.",
}
MARKS = ("listed brands get.", {"C": "brands stand.", "F": "our bar.", "U": "for a no.", "X": "can't say."})
NUMBERS = [("{{ratio_big}}", "", "How far share of mentions moves where share of answers moves 1", "{{ratio_note}}"),
           ("{{sep_mentions}}", "", "Pairs of brands that share of mentions tells apart", "Share of answers: {{sep_share}}"),
           ("{{less}}", "of {{n}}", "Categories in which share of mentions moves less", "No category is a test by itself")]
NUMBERS_X = [("{{n}}", "of 8", "Categories with enough brands", "Our rule asks for six"), ("1,584", "", "Answers we counted again", "All public before this study"), ("2", "", "Sets of questions in each category", "Put to the same three AI models")]
NOTES = ["We compare two sets of questions in each of eight categories, put to the same three AI models three times each, with web search off. The answers are from November and December 2026. We divide a brand's move by the spread between brands, so the two counts can be compared. Brands with 5% of answers or more are in.",
         "The rules were public before the scoring: github.com/thirdsystem-aias/aias, tag v1.46-prereg-r1. This text was written for every possible result before that too, and a program filled in the numbers. Later corrections are in the study's log, Entry 3. It's one of {{GROUP_N}} studies that make no new calls. All are listed at osf.io/ec6wh, folder {{GROUP_FOLDER}}."]

FIG = " Set against the gaps between brands, share of mentions moves {{ratio}} times as much as share of answers. It could be {{ci}}, and our bar was 0.90."
FOUND = {"C": "**Confirmed.**" + FIG, "F": "**Falsified.**" + FIG + " So a gain of 10% is ruled out.", "U": "**Undetermined.**" + FIG + " {0}"}
WHY = {"open": "The figure passes the bar, but the range takes in 1, where the two move alike.", "short": "The range takes in the bar, so a gain of 10% is neither shown nor ruled out.", "pairs": "The figure passes the bar, but share of mentions tells too few brands apart, and our rule asks for both."}
WHY_LESS = " The whole range is below 1, so it does move a little less."
SMALL = {"less": "**There's a small gain.** The whole range is below 1, so share of mentions moves a little less. It's under the 10% that we'd want for a second number in a report.", "more": "**It even moves more.** The whole range is above 1.", "": ""}
PAIRS = "**Telling brands apart.** Share of mentions tells apart {{sep_mentions}} of the pairs of brands, and share of answers {{sep_share}}. "
PAIRS_END = {True: "The loss is more than the three points we'd allow.", False: "We'd allow it to lose three points."}
LISTED = "**Where a gain can come from.** If one set of questions brings up more brands of our list, the shares of answers rise, and share of mentions takes that out. The two sets clearly differ in the brands an answer lists in {{n_apart}} categories. "
LISTED_END = {True: "In the others, chance between questions is enough to explain a gain.", False: "So here chance between questions is enough to explain any gain."}
WITHIN = "**Another count.** Share within each answer ran level with share of mentions when we chose. Here its figure against share of answers is {{within}} ({{within_ci}}). "
WITHIN_END = {"better": "It moved less than share of mentions.", "level": "The two are level again, by our 5% line.", "level, lower": "It moved a touch less, and by our 5% line the two are level again.", "worse": "It didn't do better than share of mentions."}
WITHIN_FEWER = " It also tells apart over three points fewer pairs than share of answers."
BY = "**Categories differ.** Share of mentions moves at least 10% less than share of answers in {{n_bar}}. The figure is lowest for {{top}} ({{top_ratio}}) and highest for {{bottom}} ({{bottom_ratio}})."
ELSE = "**Some choices matter.** We ran the numbers {{n_sides}} other ways. The figure lies on the other side of our bar in {{n_else}} of them: {{elsewhere}}."
FEW = "**Undetermined.** Only {{n}} of the eight categories have enough brands, and our rule asks for six. The figures from those that are left are public, and we draw nothing from them."
ORDER = "**The order stays.** Share of mentions divides every brand in a set by the same number, so it can't change who's ahead of whom."

ONLY = "Our rules fixed these words before we had a result. We give no other advice from this study."
TERMS = "v0.75 is our earlier study of how far a brand's share moves with other questions. Presence is the score we use today."
PLAIN = "The plain share is the share of answers: how often AI answers name a brand."
LIMITS = ["We'd seen these answers before, for other questions. This is a new count of old answers.",
          "Share of mentions depends on the list. Add a brand to it, and everybody's share falls. It can't be compared between categories or lists.",
          "Six of the eight categories are shops, restaurants and fashion houses. In those, six questions are held against 14 of another kind, and a gain there may not hold between two sets of one kind.",
          "Neither count is shown to be closer to what buyers do."]
TABLE_HEAD = ("Category", "Brands", "Move, answers", "Move, mentions", "Figure", "Listed, first set", "Listed, second set")
TABLE_LEAD = "<b>A description, with no test in any row.</b> The two moves are those of share of answers and share of mentions, in standard deviations between brands. The <i>figure</i> divides the second by the first, so under 1 share of mentions moves less. <i>Listed</i> is how many brands of our list an answer names on average. A star marks two sets that clearly differ in it, by two standard errors or more. The table describes what AI models said and is no statement about any company or its products."
TABLE_FEW = " Too few categories are left for a result, so please don't read one into this table."
DISC = {
    "conflicts_of_interest": "The author is employed by a consumer-electronics company. Other companies in the corporate group that employs the author, including its ad agencies, work with many brands, and some of those brands are in this study. The group sells headphones, owns one of the 16 headphone brands counted here, and supplies parts to several of the car brands. "
    "It has also invested in or works with makers of the AI models measured. The author's employer had no role in this research. Third System sells brand diagnostics, and a steadier number would help that offer.",
    "held_out_brands": "None. We count only the brands on our lists, 16 to 24 in a category. {{tied_line}}",
    "ai_use": "Anthropic's Claude (Claude Opus 5.6) proposed the study and wrote the rules, the code and this brief. One of the AI models measured is also a Claude model, and Claude wrote questions of the test. The author takes responsibility for the publication.",
    "independence": "Self-funded. No brand was contacted, sponsored the work or saw it before publication. Third System is independent of the School of Visual Arts.",
}
TIED = {True: "Without headphones and cars the figure is {{tied}}.", False: "We print no figure without headphones and cars, because there's no result."}


def text(res):
    h, reg = res.h, res.reg
    dot = lambda xs: ["\u2022 " + x for x in xs]      # noqa: E731
    if h != "X":
        res.set("less", None, sum(r["ratio"] < 1 for r in res.rows), V.ADDED["n_less"])
    out = {"title": TITLE[h], "stand": STAND[h], "marks": (MARKS[0], MARKS[1][h]), "notes": NOTES, "lead": TABLE_LEAD + (TABLE_FEW if h == "X" else ""),
           "disc": {**DISC, "held_out_brands": DISC["held_out_brands"].replace("{{tied_line}}", TIED[h != "X"])}, "numbers": NUMBERS if h != "X" else NUMBERS_X}
    if h == "X":
        found = [FEW, ORDER]
    else:
        s = SMALL[P.small(res)] if h == "F" else ""
        found = [FOUND[h].replace("{0}", WHY[P.why(res)] + (WHY_LESS if h == "U" and P.less_u(res) else "")), *([s] if s else []), PAIRS + PAIRS_END[res.fewer], LISTED.rstrip() + ("" if res.n_apart == res.n else " " + LISTED_END[res.n_apart > 0]), ORDER, BY, *([ELSE] if res.elsewhere else []), WITHIN + WITHIN_END[res.within + (", lower" if res.within == "level" and res.within_lower else "")] + (WITHIN_FEWER if res.within_fewer else "")]
    mean = [reg["U" if h == "X" else h] + " " + (TERMS if h == "C" else PLAIN), ONLY]
    hides = [reg["EXAMPLE"], *dot(f"{a}. Share of answers: {b}. Share of mentions: {c}." for a, b, c in reg["HIDES"]), reg["ALONE"]]
    out["sections"] = [("What we found", found), ("What we do with it", mean), ("What share of mentions hides", hides), ("What it can't show", dot(LIMITS))]
    out["split"] = 2 if h == "X" else 1
    return out


def table(res):
    from kit_v1_46 import safe
    return [(r["name"], str(r["brands"]), safe(r["share"], 2), safe(r["mentions"], 2), V.fig(r["ratio"]), safe(r["a"], 1), safe(r["b"], 1) + ("*" if r["apart"] else "")) for r in res.rows]
