"""Everything that changed in the v0.71 texts after the result was known, all of it in this file (December 23, 2026).

The blind text is texts_v0_71.py, v0_71_paper_template.md and brief_v0_71_content.py at commit fa9db1ef, written on text r3 of the registration. The
outcome was confirmed, confirmed, confirmed. Those three files are unchanged. Each entry below is (old words, new words, reason). The fill scripts
apply them to the text that the rules picked, and stop if the old words aren't there exactly once. departures() writes them out as a list.
Numbers called post hoc come from posthoc_v0_71.json."""
import json
from pathlib import Path

import values_v0_71 as V

JSON = Path(__file__).resolve().parent / "posthoc_v0_71.json"
REF = "reference completed from the source's own page"
LOCK = "the registration, or the record of deviations, changed between the blind text and the lock"
FACT = "a fact of the data that could not be known before"
CLAIM = "the blind sentence claimed more than the study shows"
SLIP = "the blind sentence described the registered method loosely or wrongly"
CHECK = "a correction asked for by the independent check of the result"
POST = "a check made after the result limits how the result can be read"

SECTION = """## 3.6 Checks made after the result

This section was planned after the result was known. It carries no verdict. The parts on the state, old names and the largest bank of a city follow an independent check by a separate session of the AI model, and were computed again for this paper.

**The city or the state.** The questions name the state as well as the city, so a model could know which banks are strong in a state and nothing about the city. A made-up model of that kind names the three banks with an office in the city that hold the most deposits in the rest of the state. It passes all four conditions of H1, with {{ph_s1}} ({{ph_s1_lo}} to {{ph_s1_hi}}) on the main figure, and it passes H3. H2 is undetermined for it. The labels are the same if the model is not told which banks have an office in the city. The registered tests therefore cannot tell knowledge of the city from knowledge of the state.

Two further checks point below the state. In {{ph_ag_n}} untied comparisons, the bank holds more in one city while its share of the rest of the state is larger for the other. The answers go with the city in {{ph_ag}} of them ({{ph_ag_p}}), and {{ph_ag_t}} more are ties. The made-up model goes with the city in {{ph_agm}} of {{ph_agm_n}}. When both cities are in the same state, the bank is named more where it holds more in all {{ph_sm}} untied comparisons, with {{ph_sm_t}} ties. The set is small, so this is support and no proof.

**Ties.** The main figure of H1 leaves out {{ph_tied}} of the {{ph_all}} comparisons of its 26 banks, or {{ph_tp}}. In {{ph_zero}} of those ties the bank is named in neither city. With every tie counted as half a success, the figure of {{loc}} ({{loc_lo}} to {{loc_hi}}) becomes {{ph_half}}. The {{loc}} is therefore the direction of a difference ({{loc_lo}} to {{loc_hi}}), and it is no measure of how often AI is right.

**Very small shares.** Naming rises steeply with the adjusted share. On average a bank appears in {{ph_b1}} of the answers for a city where it holds up to 2% of the deposits, and in {{ph_b2}} between 2% and 5%. The figure is {{ph_b3}} between 5% and 10%, {{ph_b4}} between 10% and 20%, and {{ph_b5}} above that. Part of the main result is this step: banks that are barely present are hardly ever named. The rest holds without them. When the bank has more than 5% in both cities, the mean over {{ph_5n}} banks is {{ph_5}} ({{ph_5t}} untied comparisons). With more than 10% in both it is {{ph_10}} over {{ph_10n}} banks ({{ph_10t}} comparisons). These two figures drop the rule of ten comparisons per bank.

**Deposits or branches.** Ranking the cities by a bank's share of offices gives the same result as ranking them by deposits (Section 3.5). In {{ph_opp}} untied comparisons the two point in opposite directions, and in {{ph_oppr}} of these the bank is named more where it holds more of the deposits. The mean over the {{ph_oppn}} banks involved is {{ph_oppm}}. That is too little to separate the two. Branches explain the result as well as deposits do.

**Names with no office in the area.** All {{ph_away}} of them came from the question about a checking account, and {{ph_cap}} are Capital One. The question about branches gave none, which is why its interval in Section 3.5 has no width. The other five are two for Chase, two for Huntington and one for Old National. A checking account at Capital One can be opened and used online, so these answers are no evidence that people are sent to an empty address. H3 judges the 48 panel banks only, and they are {{ph_pan}} of the {{ph_names}} names given for the cities. Among the others are Charles Schwab ({{ph_schwab}} times) and Ally ({{ph_ally}}), for which the office file shows no branch network. With them, at least {{ph_all5}} of all names are banks without a branch in the area.

**Leaders.** The leading bank is named more often than the largest giant in {{ph_lead}} of the {{hm_n}} cities. The exceptions are Louisville, Cheyenne and Rockford. In Rockford the leader's offices carried another name in 2024.

**Old names.** By the registered rule, a bank taken over since June 2023 counts for its new owner under the old name too. That is the case in {{ph_old}} lines. In Denver all 18 answers counted for PNC say FirstBank, and in Columbus, Georgia, all 18 for Pinnacle say Synovus. Without credit for old names the main figure is {{ph_o1}} ({{ph_o1_lo}} to {{ph_o1_hi}}) and the leader is ahead by {{ph_o2}} points ({{ph_o2_lo}} to {{ph_o2_hi}}). Every verdict stays the same. In Pittsburgh, six answers say \"First National Bank\", which is the panel bank FNB there. The reader left them out, and counting them would change no figure at the precision printed here.

**The largest bank of a city.** The order within a city is much looser than the comparison between cities. Among panel banks and city leaders, the one with the largest adjusted share is the most named, or tied for it, in {{ph_top}} of the 71 cities. It is named in fewer than half of the answers in {{ph_low}}. National fame still counts: in the {{ph_ch_n}} cities where Chase has an office, it holds {{ph_ch_s}} of the adjusted deposits on average and is in {{ph_ch_y}} of the answers.

**The whole country.** Asked about the United States, the three models named the same three banks every time: Bank of America, Chase and Wells Fargo for branches, and Ally, Capital One and Charles Schwab for a checking account.

**Repeats.** In at least {{ph_same}} of the {{ph_sets}} sets of three repeats, the three names are the same each time. The 18 answers for a city are therefore worth less than 18 independent ones."""

PAPER = [
    ("Whether AI Recommendations Follow Where People Bank: A Pre-Registered Test with 48 Banks in 71 US Cities\"", "Whether AI Names a Bank More Where It Is Stronger: A Pre-Registered Test with 48 Banks in 71 US Cities\"", CHECK),
    ("Right Bank, Right Town?\\\\ Whether AI Recommendations Follow Where People Bank}", "Right Bank, Right Town?\\\\ Whether AI Names a Bank More Where It Is Stronger}", CHECK),
    ("H1 is confirmed: a bank is named more often in the city where it holds more of the deposits in {{loc}} of comparisons (95% interval {{loc_lo}} to {{loc_hi}}).", "H1 is confirmed. When the answers for two cities differ, a bank is named more in the one where its share of deposits is at least twice as large in {{loc}} of comparisons, averaged over banks (95% interval {{loc_lo}} to {{loc_hi}}). With ties counted as half, the figure is {{ph_half}}.", CHECK),
    ("It holds between cities with equal numbers of home banks too.", "It holds between cities with equal numbers of home banks too. The registered tests cannot tell knowledge of the city from knowledge of the state: a made-up model that knows only each bank's share in the rest of the state passes H1. Two checks made after the result point below the state.", CHECK),
    ("no office in the metropolitan area, well under half of what the same names would give with no regard to the city (ratio","no office in the metropolitan area. That is well under half of what the same names would give with no regard to the city (ratio", "a sentence of 44 words, split"),
    ("H3 is confirmed: {{wrong}} of the banks named have no office", "H3 is confirmed: {{wrong}} of the mentions of the 48 panel banks are of a bank with no office", "only names of panel banks are judged"),
    ("The study covers one industry on one date. Deposits are money held today, and nothing here shows that being named brings customers.", "The study covers large cities, one industry and three models on one date. Deposits are money held today, and nothing here shows that being named brings customers.", CLAIM),
    ("and a bank needs ten untied comparisons.", "and a bank needs ten untied comparisons. Each of the four intervals needs eight banks.", LOCK),
    ("All intervals are 95% intervals from drawing the cities again, and for H2 the leaders.", "All intervals are 95% intervals from drawing again: the cities for H1, the leading banks for H2, and both the cities and the banks for H3.", SLIP),
    ("A refusal stays in the count of answers as one that names no bank.", "A refusal stays in the count of answers as one that names no bank. In the tests before the lock, the reader misread 16 of 499 awkward made-up answers. None of those errors added a panel bank that had not been recommended. A separate test of 60 more awkward answers found one error that did.", LOCK),
    ("In the ten worlds without a link to local share, H1 was falsely confirmed in at most 1% of studies.", "In the ten such worlds that were tried without a link to local share, H1 was falsely confirmed in at most 1% of studies. None of them had a model that knows each bank's share in the state, and Section 3.6 shows that such a model passes.", CHECK),
    ("The weakest point is a model", "Among the worlds tried, the weakest point is a model", CHECK),
    ("answers: there a run of 300 fresh studies gave 2%.", "answers. There, larger runs by two sessions of the AI model that built the study gave 1% to 3%.", LOCK),
    ("Two other sessions of the AI model that wrote them had reviewed them. The answers were collected on {{collected_on}}, at a cost of ${{cost}}. {{event_note}} The scorer ran once. The text of this paper was written for every registered outcome before the lock, and a script chose among the versions from the scorer's file and filled in the numbers.",
     "The registration was deposited at the Open Science Framework (OSF) before the first request. A free check that all three models were served passed at 18:00 UTC, just before the first request. A second start after the collection ran the check again and overwrote its file, which therefore carries a later time. The log of the coordinating session shows the first check. The answers were collected on {{collected_on}}, at a cost of ${{cost}}. {{event_note}} The scorer ran once.\n\n"
     "The record of deviations has seven numbered entries, and the first six were made before the first request. Entries 1 and 2 report two reviews by separate sessions of the AI model and what changed because of them. Entry 3 reports a check of those changes and further repairs, and Entry 4 a separate test of the reader of answers. Entry 5 moved the first allowed day from January 4, 2027 to December 23, 2026, because one of the two studies planned before this one had ended and the other was under way. "
     "Entry 6 was written after the tag. It makes clear that the session which tested the reader had written and coded the made-up answers itself, where the locked text says that it had coded them \"by hand\". Entry 7 came after the result. It records the model check and the limit about the state. No question, bank, model, bar or test changed after the lock.\n\n"
     "The text of this paper was written for every registered outcome and committed about an hour before the lock. A script chose among the versions from the scorer's file and filled in the numbers. Section 3.6 and some other passages were written or changed after the result. The file `papers/v0_71/after_v0_71.py` lists each of them with the reason.", LOCK),
    ("Of the 1,296 answers, {{answers}} count: {{answered_words}}. {{cut}}", "All {{answers}} answers count. Each gave three names, and none was a refusal. {{cut}}", FACT),
    ("Lines that name no bank are {{silent_all}}. Names that the Declarations tie to the author's employer were coded apart and are in no test: {{linked_all}}.", "Names that the Declarations tie to the author's employer were to be coded apart and counted. The count is zero.", FACT),
    ("is named more often in the city where its local share is at least twice as large in {{loc}} of comparisons", "is named more often in the city where its local share is at least twice as large in {{loc}} of the comparisons in which the answers differ, averaged over banks", "each bank has the same weight, and ties are left out"),
    ("H1 is confirmed. Over the {{loc_n}} banks with enough comparisons, a bank", "H1 is confirmed. It is judged on the {{loc_n}} banks with enough comparisons. A bank", "a sentence of 44 words, split"),
    ("All four registered conditions hold.", "With ties counted as half, the figure is {{ph_half}} (Section 3.6). All four registered conditions hold. A model that knows only the state would pass them too, which Section 3.6 shows.", CHECK),
    ("Where the city with the larger share is the farther one from the head office it is {{far}} ({{far_lo}} to {{far_hi}}), and between cities with the same number of banks at home it is {{riv}} ({{riv_lo}} to {{riv_hi}}), both against a bar of 50%.", "Where the city with the larger share is the farther one from the head office it is {{far}} ({{far_lo}} to {{far_hi}}). Between cities with the same number of banks at home it is {{riv}} ({{riv_lo}} to {{riv_hi}}). The bar for these two is 50%.", "a sentence of 44 words, split"),
    ("By model, the main figure is {{mod_words}}.", "The figure rests on {{loc_c}} untied comparisons. Another {{ph_tied}}, or {{ph_tp}}, are ties and are left out. By model, the main figure is {{mod_words}}.", "the registration asks for ties to be counted"),
    ("Against {{nat}}, the giant that the models name most in the questions about the whole country, it is", "In the questions about the whole country, Chase, Bank of America and Wells Fargo are named equally often, nine times each, and the scorer takes the first of them. Against {{nat}} the difference is", FACT),
    ("and {{wrong_s}} of the names belong to a bank with no office in the area or anywhere in the state.", "and {{wrong_s}} of the names belong to a bank with no office in the area or anywhere in the state. Nearly all of these names are one bank, Capital One, in answers about a checking account (Section 3.6).", POST),
    ("# 4. Discussion", SECTION + "\n\n# 4. Discussion", POST),
    ("The models read local markets: the same bank is named more where it is stronger, and a bank that leads a city tends to be named there ahead of a national giant. For these three models, a national average of naming would hide a good part of what a local customer is told.",
     "In these large cities, the three models name a bank more where it is stronger. In the cities with a clear local leader, that bank is usually named, and usually ahead of the largest national giant. For these three models, a national average of naming would hide large differences between cities. The registered tests leave open whether the models know the city or only the state. The checks in Section 3.6 point to the city, and they were made after the result.", CHECK),
    ("The models also know who is in town. ", "The third test concerns who is in town, and it judges 48 banks. ", CHECK),
    ("Few of the banks they name have no office in the area, against what fame alone would give. A person who follows the advice will mostly find a branch.", "Few of the panel banks that the models name have no office in the area, against what fame alone would give. A person who had asked for a bank with branches nearby and been given one of these banks would have found one, by the office file of June 2026. About three names in ten are outside the panel, and H3 says nothing about those.", "H3 judges panel banks only, and no name in the question about branches was out of town"),
    ("The result says that the answers go with local strength. It does not say through what.", "The result says that the answers go with local strength. It does not say through what. Branches explain it as well as deposits do, so the models may know where the branches are and nothing about customers.", POST),
    ("Other explanations remain. Local position may stand for local text:", "Other explanations remain. Part of the result is that a bank with a very small share of a city is hardly ever named there (Section 3.6). Local position may also stand for local text:", POST),
    ("Nothing here shows that being named brings a customer, and nothing shows that a bank can change how often it is named.",
     "Nothing here shows that being named brings a customer or a sale, and nothing shows that a bank can change how often it is named.\n\nThe result has limits of reach as well. It holds for three models on one day. Another model may answer differently, and so may an assistant that searches the web before it answers. The cities are the largest of their states or close to it, so small towns are not covered. The test is about banks with offices in at least six of these cities. It does not show that a very small bank with an office or two is named where it is strong.", "the reader should find in one place what the test does not show"),
    ("For practice, a bank should read AI answers city by city, with the number of answers beside each figure.", "For practice, a bank should read AI answers city by city, with the number of answers beside each figure. It should also look at the name that AI uses, which may be the one from before a merger.", CHECK),
    ("2. **No web search.** Assistants often search when a question names a place. The result describes what the models carry.", "2. **Three models, one day, no web search.** Assistants often search when a question names a place. The result describes what these three models carry.", CLAIM),
    ("Those leaders appear in", "The rule picks these cities because they have a clear leader. Those leaders appear in", CHECK),
    ("The registered analysis was repeated without them. {{tied_words}}", "The registered analysis was repeated without them. {{tied_words}} In the run without TD Bank and Chase, H2 also loses the cities where Chase is the giant, which leaves {{ph_hc}} cities. If those cities stay, the difference is {{ph_hk}} points.", CHECK),
    ("Table: The registered statistics on parts of the data.", "Table: The registered statistics on parts of the data. The figures for H1 leave ties out.", CHECK),
    ("![Share of comparisons in which a bank is named more often in the city where its local share is larger.", "![Share of comparisons, averaged over banks, in which a bank is named more often in the city where its local share is larger, when the answers differ. Ties are left out; counted as half, the first figure is {{ph_half}}.", "each bank has the same weight, and ties are left out"),
    ("5. **County lines.**", "5. **The city or the state.** A model that knows only each bank's share in the rest of the state would pass H1 and H3. The evidence below state level comes from two checks made after the result.\n6. **Large cities and multi-city banks.** Small towns are not covered, and very small local banks enter no test unless they lead a city.\n7. **Deposits or branches.** Branches explain the result as well as deposits do, and the study cannot tell which of them the answers follow.\n8. **County lines.**", POST),
    ("whether an assistant that looks things up follows local customers more closely.", "whether the answers of an assistant that looks things up go with local share more closely.", CHECK),
    ("**Old names.** Some brands are younger than the text that the models learned from.", "**Old names.** Some brands are younger than the text that the models learned from. A merged bank is counted under its old name too, as with FirstBank for PNC in Denver.", CHECK),
    ("Two separate sessions of the same model reviewed the registration and the code before the lock, and the second changed them.",
     "Four separate sessions of the same model examined the registration and the code before the lock. The first rebuilt the registry and the local shares with its own code and asked for changes, which the drafting session made. The second checked whose deposits and whose name each bank carries, rewrote the reader of answers and added the equal-rivals test. "
     "The third checked those changes with its own answers and its own simulations, repaired the reader and corrected the stated rate of false passes. The fourth tested the repaired reader on 166 made-up answers that it had written and coded itself, 118 of them before it opened the reader's code and 48 after, and changed nothing. "
     "In the 106 shaped like the answers the questions ask for it found no error. In 60 awkward ones it found 11, one of which counted a bank that was not named. The other last changes were left unchecked. After the result, a fifth session, which had written none of the study, reproduced every figure with a program of its own, found the limit about the state and asked for corrections. All of these checks were made by separate sessions of the same AI model and none by a person.", LOCK),
    ("[Title of the v0.40 paper to be copied from its title page.]", "*Leaders, Challengers and Ghosts: AI Answers about US Airlines and Retail Banks against Market Share and Brand Exits*.", "left open in the blind text"),
    ("Backbase. (2026). *AI visibility in US banking* [title and date to be verified].", "Backbase. (2026, July). *The compressed market: AI visibility index, US banking* (Working paper v1.2, draft). Read on December 23, 2026, at", REF),
    ("Chen, [initial to be verified]., & Koudas, N. (2026). [Title to be verified.]", "Chen, M., & Koudas, N. (2026). Location, location, generation: Where you ask matters for generative engine optimization.", REF),
    ("Chen, [initial to be verified]., Weng, [initial to be verified]., & Moro, E. (2026). [Title to be verified.]", "Chen, L., Weng, G., & Moro, E. (2026). Large language models create an uneven informational layer over cities.", REF),
    ("Kamruzzaman, M., Nguyen, [initial to be verified]., & Kim, G. L. (2024). [Title to be verified.] *arXiv preprint* arXiv:2406.13997.", "Kamruzzaman, M., Nguyen, H. M., & Kim, G. L. (2024). \"Global is good, local is bad?\": Understanding brand bias in LLMs. *arXiv preprint* arXiv:2406.13997. Accepted at EMNLP 2024.", REF),
    ("Pitenin, [initial to be verified]. (2026). [Title to be verified.]", "Pitenin, V. (2026). Invisible to the machine: Auditing AI restaurant, cafe, and bar recommendation against a complete market census.", REF),
    ("The registration is also at OSF (osf.io/ec6wh), in `v71/`.", "The registration is also at OSF (osf.io/ec6wh), in `v71/`. In the public file of codes, City National in Charleston, West Virginia, and Pinnacle in Omaha and Cheyenne stand under the panel bank's name. They are unrelated banks, and the scorer leaves them out.", CHECK),
    ("A repeat could change many rows. The table describes", "A repeat could change many rows. Merged banks are counted under their old names too: in Denver every answer counted for PNC says FirstBank, and in Columbus, Georgia, every one for Pinnacle says Synovus. The table describes", CHECK),
]

ROUND_2 = [
    "Paper abstract, 2.6, 3.6, 4 and limitation 5; report front page and 'How firm it is'; site: a made-up model that knows only the rest of the state passes H1 and H3. The two checks below state level ({{ph_ag}} of {{ph_ag_n}}; {{ph_sm}} of {{ph_sm}} with {{ph_sm_t}} ties) are labeled post hoc.",
    "Paper 2.6: the rate of false passes holds for the worlds that were tried.",
    "Paper subtitle and report title: 'AI names a bank more where it's stronger'. 'AI knows your city', 'the models read local markets' and 'AI follows local strength' are gone.",
    "Everywhere: {{loc}} stands with 'when the answers differ' and with {{ph_half}} for ties as half. Ties are {{ph_tp}} of the comparisons of the 26 banks.",
    "Everywhere: {{wrong}} is of the mentions of the 48 panel banks. Capital One's account is online, so nobody is said to be sent to an empty address.",
    "Paper 3.6 and the tables: {{ph_old}} lines credited under old names, and the results without them.",
    "Report advice: 'where you're missing' and the advice to read a gap are gone.",
    "Paper 3.5: a note on the run without TD Bank and Chase.",
    "Paper 3.6, 4 and limitation 7; report: branches explain the result as well as deposits do.",
    "Paper 3.6: the largest bank of a city is the most named in {{ph_top}} of 71 cities.",
    "Paper 2.7: the model check and Entry 7. Paper, use of AI tools: the fifth session, and that no person made the checks.",
    "Five references completed from their own pages.",
    "A site text was written.",
]

REPORT_TITLE = ("AI knows your town: it names the banks people there use", "AI names banks more often where they’re strong", "the author's approved title, December 23, 2026")
REPORT_KICKER = ("BRIEF · DOES AI RECOMMEND THE BANKS THAT PEOPLE IN A CITY USE?", "BRIEF · 48 BANKS IN 71 LARGE US CITIES", "the title now says it, and the old line spoke of what people use")
REPORT_LABEL = ("AIAS™ v0.71 · 2027", "AIAS™ v0.71 · DECEMBER 2026", LOCK)
REPORT_STAND = ("so its national size can’t explain the result.", "so its national size can’t explain the result. Our tests can’t tell whether AI knows the city or only the state.", CHECK)
REPORT_CARDS = [
    ("Of the time, named more where it’s stronger", "When answers differ: named more where it’s stronger", "ties are left out of the figure"),
    ("95% interval {{loc_lo}} to {{loc_hi}}. Chance is 50%", "Cities at least twofold apart.\n95% interval {{loc_lo}} to {{loc_hi}}. With ties as half: {{ph_half}}", CHECK),
    ("Of answers name the city’s leading bank", "Of answers name the local leader, in 31 cities with a giant too", CHECK),
    ("Of the banks named have no office in the area", "Of the mentions of our 48 banks: no office nearby", "only panel banks are judged"),
]
REPORT_TABLE = ("The table describes what the models said.", "Merged banks count under their old names too: in Denver every answer counted for PNC says FirstBank, and in Columbus, Georgia, every one for Pinnacle says Synovus. The table describes what the models said.", CHECK)
REPORT = [
    ("<b>AI follows local strength.</b>", "<b>AI names a bank more where it’s stronger.</b>", CHECK),
    ("A bank is named more in the city where it holds at least twice the share in {{loc}} of comparisons (95% interval {{loc_lo}} to {{loc_hi}}).", "We compare cities where a bank’s share differs at least twofold. When the answers differ, it’s named more in the stronger city {{loc}} of the time, averaged over banks (95% interval {{loc_lo}} to {{loc_hi}}). In {{ph_tp}} of comparisons there’s no difference. Counting those as half, it’s {{ph_half}}.", CHECK),
    ("It also holds away from", "The pattern also holds away from", "'it' was unclear after the sentence on ties"),
    ("and between cities with equal numbers of home banks.", "and between cities with equal numbers of home banks. Part of it is simple: banks with a tiny share are hardly ever named.", POST),
    ("<b>The leader beats the giant.</b>", "<b>The local leader usually beats the giant.</b>", CHECK),
    ("In {{hm_n}} cities a bank that isn’t one of the four giants clearly leads.", "In 32 cities a bank that isn’t one of the four giants clearly leads, and {{hm_n}} of them have a giant to compare it with.", "a correction asked for by the check before publication, December 23, 2026"),
    ("a gap of {{hm}} points ({{hm_lo}} to {{hm_hi}}).", "a gap of {{hm}} points ({{hm_lo}} to {{hm_hi}}). The leader comes first in {{ph_lead}} of them. In Louisville, Cheyenne and Rockford the giant does.", CHECK),
    ("<b>AI mostly knows who’s in town.</b>", "<b>Our 48 banks are mostly named where they have an office.</b>", CHECK),
    ("{{wrong}} of the banks it named have no office in the area. If it ignored the city, that would be {{blind}}.", "{{wrong}} of their mentions were for a city area where the bank has no office. If AI ignored the city, that would be {{blind}}. Nearly all were Capital One, in answers about a checking account, which it offers online. When we asked for branches nearby, there were none.", FACT),
    ("A bank’s national size can’t explain the result, because each bank is compared with itself. Its history and fame in a city still can.",
     "Each bank is compared with itself, so its national size can’t explain the result. Three other things can. <b>The state:</b> a made-up AI that knows only which banks are strong in the rest of the state passes our main test. Two checks we added after the result point to the city: where city and state disagree and the answers differ, they go with the city in {{ph_ag}} of {{ph_ag_n}} cases. <b>Branches:</b> they explain the result as well as deposits do. <b>Local fame:</b> we can’t separate it.", CHECK),
    ("A national average hides where you’re strong and where you’re missing.", "A national average can hide big differences between cities.", CHECK),
    ("Set your share of answers in a market beside your share of customers there. The gap is the question to ask.", "Look at the name AI uses. After a merger it may still be the old one: in Denver, AI says FirstBank where the bank is now PNC.", CHECK),
    ("It covers banks, three models and one date, without web search. We haven’t tested whether it holds in your industry.", "It covers large cities, three models and one day, without web search. Other models, AI that searches, small towns and very small banks could look different. We haven’t tested whether it holds in your industry.", "the reader should find in one place what the test does not show"),
    ("Two other Claude sessions reviewed the plan and the code.", "Four other Claude sessions examined the plan and the code. A fifth reproduced the result and asked for corrections, and passages were changed after it.", LOCK),
]

FINAL_SAID = "The author’s statement: “I read this report and approved it. I didn’t read the full paper.”"
FINAL = [                                                                       # both follow from publishing the report before the paper
    ("The paper’s Declarations name them all.", "The paper’s Declarations name them all; the paper is being finished and isn’t public yet."),
    ("The paper has the full method and limits.", "The paper, still being finished, has the full method and limits."),
]


def values(res):
    """The post hoc numbers, and a stop if the outcome isn't the one that this file was written for."""
    assert res.h == ("CONFIRMED",) * 3, "this file was written for confirmed, confirmed, confirmed"
    p = json.loads(JSON.read_text(encoding="utf-8"))
    put = lambda k, x, s, src: res.set("ph_" + k, x, s, "posthoc_v0_71.json (post hoc): " + src)      # noqa: E731
    n = lambda k, x, src: put(k, x, f"{x:,}", src)      # noqa: E731
    pc = lambda k, x, src: put(k, x, V.percent(x), src)      # noqa: E731
    c = p["comparisons_of_the_26_banks"]
    put("tp", c["tied"] / c["all"], V.percent(c["tied"] / c["all"]), "comparisons_of_the_26_banks, tied over all")
    assert c["untied"] == res.v["H_Local"]["comparisons"] and c["tied"] + c["untied"] == c["all"] and .2 < c["tied"] / c["all"] < .28
    for k, f in (("all", "all"), ("tied", "tied"), ("zero", "tied_because_named_in_neither_city")):
        n(k, c[f], "comparisons_of_the_26_banks." + f)
    pc("half", p["ties_counted_as_half"]["mean_over_banks"], "ties_counted_as_half")
    for i, b in enumerate(p["naming_rate_by_adjusted_share"], 1):
        pc(f"b{i}", b["mean_naming_rate"], f"naming_rate_by_adjusted_share, up to {b['up_to']}")
    res.bands = p["naming_rate_by_adjusted_share"]
    for k, x in (("5", p["both_cities_above"]["0.05"]), ("10", p["both_cities_above"]["0.1"])):
        pc(k, x["mean_over_banks"], f"both_cities_above {k}%"), n(k + "n", x["banks"], "both_cities_above"), n(k + "t", x["untied"], "both_cities_above")
    x = p["offices_point_the_other_way"]
    n("opp", x["untied"], "offices_point_the_other_way"), n("oppr", x["right"], "offices_point_the_other_way"), n("oppn", x["banks"], "offices_point_the_other_way"), pc("oppm", x["mean_over_banks"], "offices_point_the_other_way")
    a = p["no_office_in_the_area"]
    assert all(k.startswith("account: ") for k in a["without_office"]) and abs(sum(a["without_office"].values()) / a["names_of_panel_banks"] - res.v["H_Map"]["wrong_town_rate"]) < .0005
    assert .28 < 1 - a["names_of_panel_banks"] / a["names_given_for_cities"] < .32
    n("away", sum(a["without_office"].values()), "no_office_in_the_area"), n("cap", a["without_office"]["account: Capital One"], "no_office_in_the_area")
    n("pan", a["names_of_panel_banks"], "no_office_in_the_area"), n("names", a["names_given_for_cities"], "no_office_in_the_area")
    n("schwab", sum(v for k, v in a["schwab_and_ally"].items() if "Schwab" in k), "schwab_and_ally"), n("ally", sum(v for k, v in a["schwab_and_ally"].items() if "Ally" in k), "schwab_and_ally")
    put("all5", (sum(a["without_office"].values()) + sum(a["schwab_and_ally"].values())) / a["names_given_for_cities"], V.percent((sum(a["without_office"].values()) + sum(a["schwab_and_ally"].values())) / a["names_given_for_cities"], 1), "no_office_in_the_area")
    assert sorted(a["without_office"].values()) == [1, 2, 2, 118]
    m, w = p["state_model"], p["state_model_without_the_office_check"]
    assert all(x["verdicts"] == {"H_Local": "CONFIRMED", "H_Hometown": "UNDETERMINED", "H_Map": "CONFIRMED"} for x in (m, w))
    o = p["old_names"]["without_them"]
    assert set(o["verdicts"].values()) == {"CONFIRMED"} and p["old_names"]["names"]["FirstBank -> PNC"] == 18 and p["old_names"]["names"]["Synovus -> Pinnacle"] + p["old_names"]["names"]["Synovus Bank -> Pinnacle"] == 18
    n("old", p["old_names"]["lines"], "old_names")
    for k, x, f in (("s1", m["H_Local"], V.percent), ("o1", o["H_Local"], V.percent), ("o2", o["H_Hometown"], lambda z: V.safe(z, 100, 0))):
        for e, g in (("", "value"), ("_lo", "low"), ("_hi", "high")):
            put(k + e, x[g], f(x[g]), "state_model" if k == "s1" else "old_names.without_them")
    x, z = p["rest_of_state_points_the_other_way"], p["two_cities_of_one_state"]
    n("ag", x["right"], "rest_of_state_points_the_other_way"), n("ag_n", x["untied"], "rest_of_state_points_the_other_way"), n("ag_t", x["tied"], "rest_of_state_points_the_other_way"), pc("ag_p", x["right"] / x["untied"], "rest_of_state_points_the_other_way")
    n("agm", x["state_model_right"], "rest_of_state_points_the_other_way"), n("agm_n", x["state_model_untied"], "rest_of_state_points_the_other_way")
    assert z["right"] == z["untied"]
    n("sm", z["untied"], "two_cities_of_one_state"), n("sm_t", z["tied"], "two_cities_of_one_state")
    q = p["largest_bank_in_the_city"]
    n("top", q["most_named_or_tied"], "largest_bank_in_the_city"), n("low", q["named_in_under_half"], "largest_bank_in_the_city")
    q = p["chase"]
    n("ch_n", q["cities"], "chase"), pc("ch_s", q["mean_adjusted_share"], "chase"), pc("ch_y", q["mean_naming_rate"], "chase")
    q = p["hometown_without_TD_Bank_and_Chase"]
    n("hc", q["cities_in_the_scorer"], "hometown_without_TD_Bank_and_Chase"), put("hk", q["if_cities_with_Chase_as_giant_stay"]["value"], V.safe(q["if_cities_with_Chase_as_giant_stay"]["value"], 100, 0), "hometown_without_TD_Bank_and_Chase")
    h = p["leader_against_giant"]
    assert [x[0].split(",")[0] for x in h["giant_named_more"]] == ["Louisville", "Cheyenne", "Rockford"] and not h["tied"] and h["cities"] == res.v["H_Hometown"]["cities"]
    n("lead", h["leader_named_more"], "leader_against_giant")
    r = p["repeats"]
    n("same", sum(r["same_three_names_all_three_times"].values()), "repeats"), n("sets", r["sets_of_three_repeats"], "repeats")
    nat = {q: {("Chase" if k == "Chase Bank" else "Schwab" if "Schwab" in k else k) for k in x} for q, x in p["national_questions"].items()}
    assert nat == {"account": {"Capital One", "Ally Bank", "Schwab"}, "branch": {"Bank of America", "Wells Fargo", "Chase"}} and all(sum(x.values()) == 27 for x in p["national_questions"].values())
    assert p["linked_names"] == 0 and min(res.v["answered"].values()) == 1 and all(res.v["descriptives"]["names_given_" + m]["NONE"] == 0 for m, _ in V.MODELS)


def change(text, pairs):
    for old, new, _ in pairs:
        assert text.count(old) == 1, (text.count(old), old)
        text = text.replace(old, new)
    return text


def departures(res):
    """The list of departures, before and after, with the printed numbers."""
    f = lambda s: V.fill(s, res, check=False)[0].replace("|", "/")      # noqa: E731
    out = ["# v0.71: every departure from the blind text", "", "Draft 2, after the independent check of the same day. The before and after below compare the blind text with this draft. What changed since draft 1 is listed at the end.", "", "The blind text is commit `fa9db1ef`, December 23, 2026, 07:53 (US Central), about an hour before the lock and four hours before the first request. Each entry gives the words before, the words after and the reason.", ""]
    for title, xs in (("Paper", PAPER), ("Report", [REPORT_TITLE, REPORT_KICKER, REPORT_LABEL, REPORT_STAND, *REPORT_CARDS, REPORT_TABLE, *REPORT, ("(no second chart)", "A chart on page 2: how often a bank is named, by its share of a city's deposits. Made after the result and labeled so.", "page 2 was half empty, and the chart shows the step at small shares")])):
        out += [f"## {title}", ""]
        for i, (a, b, why) in enumerate(xs, 1):
            out += [f"**{i}. Why:** {why}.", "", "*Before:* " + f(a), "", "*After:* " + f(b), ""]
    out += ["## The final report", "", "The author's statement replaced its placeholder, and the report says that the paper is being finished and isn't public yet. December 23, 2026.", ""]
    out += ["## Changed since draft 1", "", "Draft 1 is commit `868a9791`. An independent session reproduced the figures and asked for these changes.", ""] + ["- " + f(x) for x in ROUND_2] + [""]
    return "\n".join(out)
