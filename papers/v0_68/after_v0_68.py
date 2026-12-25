"""Everything that changed in the v0.68 texts after the result was known, all of it in this file (December 23, 2026).

The blind text is texts_v0_68.py, v0_68_paper_template.md, brief_v0_68_content.py and site_v0_68.py at commit 94eb51c9, written
before the first request. The outcome was confirmed, marginal, confirmed, confirmed, confirmed (H1 to H5). Each entry below is
(place, old words, new words, reason). The scripts apply them to the text that the rules picked and stop if the old words aren't
there exactly once. No verdict and no number of the scorer changes.
Usage: after_v0_68.py --list     writes CHANGES_AFTER_RESULT.md from the entries"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RIDERS = {"v138": ("v1.38", "16dd198f", "osf/methodology/v1_38/data/v138_verdicts.json"), "v139": ("v1.39", "90157db0", "osf/methodology/v1_39/data/v139_verdicts.json")}

PLAIN = "a figure of zero, a decimal of hours or a repeated name read badly"
FACT = "a fact that could not be known before the answers"
WEAKER = "the blind sentence claimed more than the study shows"
NULL = "the blind text spoke of what the questions alone give, and the independent check showed how far that figure can be read"
CLEAR = "the blind sentence was hard to follow"
ASKED = "asked for by the coordinating session after the result: the plain wording, or one sentence on each re-analysis"
OFTEN = "the main secondary result was missing from the short text"

CHECK = "correction from the independent check of the result by a separate session of Claude"
REFS = "the open reference was looked up on December 23, 2026"

PAPER = [
    ("Abstract", "in one window of {{hours}} hours", "in one window of three hours", PLAIN),
    ("Abstract", "The claim covers these six models", "The size of the drop is uncertain. Counting only the first five names of each answer, a check made after the result, gives {{f5}} ({{f5_lo}} to {{f5_hi}}). The claim covers these six models", CHECK + "; the weakest point belongs in the abstract"),
    ("1", "One varies the persona of the buyer and the reasoning effort (arXiv:2605.30207) [REF TO VERIFY: authors and title]. Another repeats the same queries over hours to weeks (arXiv:2610.19608) [REF TO VERIFY: authors and title].",
     "One varies the persona of the buyer and the reasoning effort (Jack et al., 2026). Another repeats the same questions to one vendor's model over hours to weeks (Żatuchin, 2026).", REFS),
    ("1", "Evertune reported in March 2026 that a new small GPT model recommended about 37% fewer brands than the one before it [REF TO VERIFY: page address]. Pixelmojo scored one brand on an old and a new GPT model in October 2026 and found a difference of 4 points or less [REF TO VERIFY: page address].",
     "One reports that GPT-5.4 mini recommended 37% fewer brands than GPT-5 mini, and gives no settings (Robinson, 2026). The other scored one brand three times on GPT-4o mini and on GPT-6 Luna and found differences of 4 points or less (Pilapil, 2026).", REFS),
    ("References", "Laurent" if False else "Malthouse, E., Lee,", "Jack, W., Lehman, N., Maloney, K., & Xu, S. (2026). Persona conditioning of brand recommendations in retrieval-augmented commercial chat: A prominence-stratified cross-provider audit. *arXiv preprint* arXiv:2605.30207.\n\nMalthouse, E., Lee,", REFS),
    ("References", "Steenkamp, J.-B. E. M., & Baumgartner, H. (1998). Assessing", "Pilapil, L. (2026, October 16). Why Radar scores may move after our ChatGPT model change. *Pixelmojo*. Read on December 23, 2026, at <https://www.pixelmojo.io/blogs/radar-chatgpt-model-change-gpt-6-luna-scores>\n\nRobinson, W. (2026, March 19). ChatGPT gets pickier: GPT-5.4 mini recommends 37% fewer brands. *Evertune*. Read on December 23, 2026, at <https://www.evertune.ai/resources/insights-on-ai/chatgpt-gets-pickier-gpt-5-4-mini-recommends-37-percent-fewer-brands>\n\nSteenkamp, J.-B. E. M., & Baumgartner, H. (1998). Assessing", REFS),
    ("References", "*Organizational Research Methods, 3*(1), 4-70.", "*Organizational Research Methods, 3*(1), 4-70.\n\nŻatuchin, D. (2026). Forecasting brand mentions in LLM answers: Frozen predictions evaluated from hours to weeks. *arXiv preprint* arXiv:2610.19608 (version 2).", REFS),
    ("Abstract", "The score was {{pt_size}} points higher", "How often a brand is named, a simpler count, mostly kept its order across the change ({{across_i}}, {{across_lo_i}} to {{across_hi_i}}, over {{n_i}} brands). The score was {{pt_size}} points higher", OFTEN),
    ("2.9", "The scorer ran once. The text of this paper was written for every registered outcome before any answer existed, and a script chose among the versions from the scorer's file and filled in the numbers.",
     "One request of the third round timed out and was sent again at the end. The scorer ran once.\n\nThe text of this paper was written for every registered outcome before any answer existed, and a script chose among the versions from the scorer's file and filled in the numbers. Its two commits, `e8f5ef23` (13:47 UTC) and `94eb51c9` (13:51 UTC), are named in the record of deviations (Entry 4), which was committed before the first request. The wording changed after the result in the places listed in `CHANGES_AFTER_RESULT.md`, each with its reason. The two further readings of Section 3.6 were declared in Entry 3. Their code was committed before the answers were coded. A second program, committed before the first request, gives the same figures.", FACT),
    ("3.1", "Of the 2,520 answers planned, {{n_answers}} count and {{n_missing}} are missing.", "All {{n_answers}} answers planned were collected, and all count.", PLAIN),
    ("3.1", "The output limit cut {{cut_total}} answers, below 5% for every model.", "No answer was cut by the output limit.", PLAIN),
    ("3.2", "The observed {{across_s}} cannot be told apart from that (p {{null_p}}). What carries over could be the questions alone.",
     "The observed {{across_s}} gives no sign that anything carried over beyond the questions and how often each brand comes up in them. It is not shown to be lower than that average either. The gap is {{gap}}, with a 95% interval from {{gap_lo}} to {{gap_hi}} when the brands are drawn again as well (post hoc). The comparison was planned without a verdict, and it does not say what caused the drop.", NULL),
    ("3.2", "Table: The registered tests. Repeat and across are mean rank correlations; brackets hold 95% intervals.",
     "Table: The registered tests. Repeat and across are mean rank correlations; brackets hold 95% intervals. Each figure is rounded from its full value, so a drop can differ by 0.01 from the two figures beside it.", "0.73 less 0.30 is printed as 0.44"),
    ("3.3", "Asked again, the same models give the order by inclusion at {{again_i}}, so the change of models costs it {{drop_i}} (95% interval {{drop_lo_i}} to {{drop_hi_i}}).",
     "Asked again, the same models give the order by inclusion at {{again_i}}. The change of models therefore costs this order something too, {{drop_i}} (95% interval {{drop_lo_i}} to {{drop_hi_i}}), about a third of what it costs the score. The figure of {{across_i}} includes 12 brands that none of the six models ever named. Without them it is {{inc100}} (post hoc).", WEAKER + "; " + CHECK),
    ("3.3", "so the table also shows how closely each follows the inclusion rate.", "so the table also shows how closely each follows the inclusion rate. On this set kappa and AC1 lose less than the score does, and their intervals still lie above zero.", FACT),
    ("3.6", "# 4. Discussion", """## 3.7 Two registered re-analyses of these answers

Two other registrations used the same answers for questions of their own. The tags of both were on GitHub before the first request, the second by about one minute. The second one's copy at OSF arrived 16 to 19 minutes after that request, so it shows only that the text was fixed before the answers were committed, coded and scored. The first (`v1.38-prereg-r1`) asked whether brands that stood higher in long lists are named more here than others with the same past naming rate. It is undetermined (partial rank correlation {{r38}}, 95% interval {{r38_lo}} to {{r38_hi}}, over {{r38_n}} brands), and none of the {{r38_never}} brands never named before was named by the newest models. The second (`v1.39-prereg-r1`) asked whether each brand's jump in naming rate between the generations, seen in earlier waves, comes back with matched settings. It is confirmed, as the archive led us to expect (correlation {{r39}}, 95% interval {{r39_lo}} to {{r39_hi}}). Its second test is confirmed too, again as the archive led us to expect. A brand's own earlier jump, in place of its category's average, makes the average miss in guessing the newest rate {{r39_gain}} smaller (95% interval {{r39_gain_lo}} to {{r39_gain_hi}}). A simpler number does better. The newest models' earlier rate, taken as it stood, misses by {{miss_new}} points, and the older rate plus the brand's own jump by {{miss_own}}.

## 3.8 An independent check, and the weakest point

A separate session of Claude, which had written none of the code, checked the result. It is the same model that wrote the study, and no person took part. It wrote its own statistics, which give every registered estimate again, and its own name finder, which gives the same verdicts and a drop of 0.40. It also read the names counted in 175 answers drawn at random, searched all the answers for the errors it found, and tried other explanations. The figures below were computed again for this paper. All are post hoc.

**Coding errors do not make the result.** The errors lean towards the older models (Section 5, item 8). Correcting all of them makes the drop larger: {{fix}} (95% interval {{fix_lo}} to {{fix_hi}}) in place of {{fix_was}}.

**The weakest point is the size of the drop.** When only the first five names of each answer count, the drop is {{f5}} (95% interval {{f5_lo}} to {{f5_hi}}) on {{f5_n}} brands. The same {{f5_n}} brands give {{f5_all}} with every name counted. With the first four names it is {{f4}} ({{f4_lo}} to {{f4_hi}}) on {{f4_n}} brands. The drop stays above zero each time, and part of its size may sit in names that come late in an answer.

# 4. Discussion""", ASKED),
    ("4", "The loss shows on both measures. The models name brands about equally often in another pattern, and they do so in answer to other questions.",
     "The loss shows on both measures. Which brands the models name evenly changed, and so did the brands on which they agree question by question.", CLEAR),
    ("4", "The settings alone cannot explain it.", "The settings alone cannot explain it. The answers of December 3, given with the earlier settings, also agree with the present ones about as well as these agree among themselves (Section 3.5).", FACT),
    ("4", "At Google the change is also one from a small model to a large one.", "At Google the change is also one from a small model to a large one, and the drop remains without Google's models (Table 6).", FACT),
    ("4", "How often a brand is named kept its order across the change, at {{across_i}}, and it is the steadier number for tracking.",
     "In plain words, the order by how often AI names a brand mostly carried over ({{across_i}}, against {{again_i}} asked again). The order by how evenly the models name it mostly did not ({{across_s}} against {{again_s}}). Readings of Consistency from before and after such a change should not be compared. How often a brand is named is the steadier number for tracking, and single brands still jumped (Section 3.7). A rate from before the change should not be set beside one from after it unless both sets of models were asked side by side.", WEAKER + "; " + ASKED),
    ("5", "A brand without a score cannot lose one. A few brands that are named almost every time have no score either, because the ratio cannot be computed for them.", "A brand without a score cannot lose one.", "no brand was in this position"),
    ("5", "**Nobody read the answers.** Rules found the names on a list. A brand written in a way that nobody listed is missed in both generations.",
     "**No person read the answers.** Rules found the names on a list, and they erred. \"MAC\" alone was not counted, as the registration says, and this happened more in the older models' answers ({{mac_o}}, all from Claude Opus 4.5) than in the newest ({{mac_n}}). \"L'Oréal\" alone was missed in {{lor_o}} and {{lor_n}}. Henry Ford was counted as Ford in {{ford}} answers of Gemini 4 Carbon, and \"a patron of the arts\" as Patrón in one of Gemini 2.5 Flash-Lite. Correcting all of it makes the drop larger ({{fix}}, 95% interval {{fix_lo}} to {{fix_hi}}, post hoc).", CHECK),
    ("5", "Some outside studies are described from their abstracts or from press reports.", "Some outside studies are described from their abstracts, from summaries of their pages or from press reports.", REFS),
    ("Use of AI tools", "No person checked the code. {{author_read}}", "A further session, which had written none of it, checked the result (Section 3.8). No person checked the code. {{author_read}}", CHECK),
    ("Figure 2", "Only brands with a score in every round are shown.](", "Only brands with a score in every round are shown. MAC stands where the registered coding puts it, at 79 and 81; corrected, it would stand at {{mac_so}} and {{mac_sn}} (Appendix).](", CHECK),
    ("Appendix", "The table describes what the models said and is no statement about any company or its products.\n\n§", "The table describes what the models said and is no statement about any company or its products.\n\n**MAC has two rows.** The registered coding does not count \"MAC\" alone, which one older model writes in nearly every makeup answer. The first row is as registered, and the second counts it (post hoc). The same check would move no other brand's share of answers by more than {{other_max}} points.\n\n§", CHECK),
    ("5", "Four rounds within {{hours}} hours measure", "Four rounds within three hours measure", PLAIN),
    ("Appendix", "It had fewer than six mentions there, or it was named in every answer of two of the three runs, where the ratio does not exist.", "It had fewer than six mentions there.", "no brand was in this position"),
]

REPORT_TITLE = ("Title", "New AI models, new brand order. Start your baseline again", "When the AI changes, one brand score mostly holds and the other doesn’t", "the author's approved title, December 23, 2026")
REPORT_CARD = ("Front page, third figure", "{{n_s}} | Brands with a score every time | Of 112 on our lists", "{{across_i}} | The same match, on how often a brand is named | Older against newest models, 112 brands", "the front page speaks of both counts and showed only one; the number of brands stands under the chart")
REPORT_CARD_1 = ("Front page, first figure", "Match in brand order, older against newest models", "Match in order on Consistency, older against newest models", "the third figure is now about another count, so the first has to name its own")
REPORT_AI = ("Disclosures", "drafted this brief before any answer existed.", "drafted this brief before any answer existed. A few sentences changed after the result and are listed with the paper.", FACT)
REPORT = [
    ("Front page", "The models moved it.", "How often AI names a brand mostly carried over. How evenly mostly didn’t.", ASKED + "; " + CHECK),
    ("What we found", "The difference is {{drop_s}} (95% interval {{drop_lo_s}} to {{drop_hi_s}}).", "The difference is {{drop_s}} (95% interval {{drop_lo_s}} to {{drop_hi_s}}). We see no sign that anything carried over beyond the questions and how often each brand comes up.", NULL),
    ("What we found", "<b>How often a brand is named carries over.</b> By that simpler count the match between older and newest models is {{across_i}} (95% interval {{across_lo_i}} to {{across_hi_i}}). It’s the steadier number to track.",
     "<b>How often a brand is named mostly carries over.</b> By that simpler count the match between older and newest models is {{across_i}} (95% interval {{across_lo_i}} to {{across_hi_i}}), against {{again_i}} when we ask again. It’s the steadier number to track, though single brands still jumped.", WEAKER),
    ("What we found", "<b>The order changes with the models.</b>", "<b>The order mostly didn’t carry over.</b>", CHECK),
    ("What we found", "The newest models put them in another one ({{across_s}}).", "Older and newest models match at {{across_s}}.", CHECK),
    ("How firm it is", "The rules were public before we asked.", "<b>The weakest point is the size.</b> If only the first five names of each answer count, the difference is {{f5}} (95% interval {{f5_lo}} to {{f5_hi}}). We checked that after the result. No person checked our work. A separate Claude session did: every result held, and fixing the naming errors it found makes the difference larger ({{fix}}).\x00The rules were public before we asked.", CHECK),
    ("What to do", "When your provider replaces its models, start a new baseline for Consistency. Don’t join the old line to the new one.",
     "When your provider replaces its models, start a new baseline for Consistency. Don’t compare readings from before and after.", ASKED),
]
SITE = [
    ("Two lines", "The newest models put the brands in another order on Consistency, more than asking twice does ({{across_s}} against {{again_s}}, where 1 is the same order).", "The order of brands on Consistency mostly didn’t carry over from the older to the newest ({{across_s}} against {{again_s}} when I ask the same models twice, where 1 is the same order).", CHECK),
    ("Two lines", "If your provider replaces its models, start a new baseline for Consistency.",
     "The order by how often AI names a brand mostly did ({{across_i}} against {{again_i}}). Don’t compare Consistency from before and after the models are replaced. Start a new baseline.", ASKED),
    ("In short", "in {{hours}} hours.", "in three hours.", PLAIN),
    ("In short", "so the test is confirmed. ", "so the test is confirmed. How often a brand is named, a simpler count, held up better: {{across_i}} between older and newest models (95% interval {{across_lo_i}} to {{across_hi_i}}), against {{again_i}} asked again. ", OFTEN),
    ("In short", "It doesn’t show what in the newer models matters", "The weakest point is the size: if I count only the first five names of each answer, the difference is {{f5}} ({{f5_lo}} to {{f5_hi}}), checked after the result. No person checked the work. A separate Claude session did, and every result held. The study doesn’t show what in the newer models matters", CHECK),
    ("In short", "It covers these six models and for the {{n_s}} brands", "The main test covers these six models and the {{n_s}} brands", "a slip of grammar in the blind text"),
    ("Under the table", " A difference below zero means that the match was a little better across the change.", "", "no difference is below zero"),
    ("If your brand isn’t in the table", "at least six times in a round, and it can be missing for a few that AI names almost every time.", "at least six times in a round.", "no brand was in this position"),
]
REPORT_TABLE = ("Table page", " A difference below zero means that the match was a little better across.", "", "no difference is below zero")

REPORT_NOTE = ("Table page, note", "The paper has a table with every brand.", "The paper will have a table with every brand.", "a correction asked for by the check before publication, December 23, 2026")
FINAL_SAID = "The author’s statement: “I read this report and approved it. I didn’t read the full paper.”"
FINAL = [                                                                       # both follow from publishing the report before the paper
    ("The paper’s Declarations name them.", "The paper’s Declarations name them; the paper is being finished and isn’t public yet."),
    ("The paper has the full method, the limits and every brand.", "The paper, still being finished, has the full method, the limits and every brand."),
]


def values(res):
    """The figures of the two re-analyses, from their own files at the commit of their result, and one share."""
    import values_v0_68 as V
    x = {}
    for k, (name, ref, path) in RIDERS.items():
        x[k] = json.loads(subprocess.run(["git", "show", f"{ref}:{path}"], cwd=V.ROOT, capture_output=True, check=True).stdout)
        assert x[k]["timing"]["locked_before_the_first_answer"]
    a, b, c = x["v138"]["H_Bench_Next"], x["v139"]["H_Jump_Travels"], x["v139"]["H_Own_Jump_Helps"]
    assert (a["verdict"], b["verdict"], c["verdict"]) == ("UNDETERMINED", "CONFIRMED", "CONFIRMED")
    never = x["v138"]["described_without_a_verdict"]["named_at_all"].values()
    assert sum(q["named"] for q in never) == 0
    s8, s9 = "v138_verdicts.json at 16dd198f", "v139_verdicts.json at 90157db0"
    for k, v, p, s in (("r38", a["partial_r"], V.safe(a["partial_r"]), s8), ("r38_lo", a["interval_95"][0], V.safe(a["interval_95"][0]), s8), ("r38_hi", a["interval_95"][1], V.safe(a["interval_95"][1]), s8),
                       ("r38_n", a["brands"], a["brands"], s8), ("r38_never", sum(q["brands"] for q in never), sum(q["brands"] for q in never), s8),
                       ("r39", b["r"], V.safe(b["r"]), s9), ("r39_lo", b["interval_95"][0], V.safe(b["interval_95"][0]), s9), ("r39_hi", b["interval_95"][1], V.safe(b["interval_95"][1]), s9),
                       ("r39_gain", c["gain"], V.percent(c["gain"]), s9), ("r39_gain_lo", c["interval_95"][0], V.percent(c["interval_95"][0]), s9), ("r39_gain_hi", c["interval_95"][1], V.percent(c["interval_95"][1]), s9)):
        res.set(k, v, p, s)
    d, h = x["v139"]["described_without_a_verdict"], json.loads((HERE / "posthoc_v0_68.json").read_text(encoding="utf-8"))
    ph = lambda k, v, p: res.set(k, v, p, "posthoc_v0_68.json")      # noqa: E731
    for k, v in (("miss_new", d["miss_with_the_archived_newest_rate_as_it_is"]), ("miss_own", c["miss_with_the_brands_own_jump"])):
        res.set(k, v, V.rnd(100 * v, 1), s9)
    f, was, q = h["coding"]["all_four_corrected"], h["coding"]["as_registered"], h["questions_only"]
    ph("fix", f["drop"], V.safe(f["drop"], 3)), ph("fix_lo", f["lo"], V.safe(f["lo"], 3)), ph("fix_hi", f["hi"], V.safe(f["hi"], 3)), ph("fix_was", was["drop"], V.safe(was["drop"], 3))
    for n in (5, 4):
        z = h[f"first_{n}_names"]
        for k, v in (("", z["drop"]), ("_lo", z["lo"]), ("_hi", z["hi"]), ("_all", z["same_brands_with_all_names"]["drop"])):
            ph(f"f{n}{k}", v, V.safe(v))
        ph(f"f{n}_n", z["brands"], z["brands"])
    ph("gap", q["gap"], V.safe(q["gap"])), ph("gap_lo", q["lo"], V.safe(q["lo"])), ph("gap_hi", q["hi"], V.safe(q["hi"]))
    ph("inc100", h["inclusion_named_brands_only"]["across"], V.safe(h["inclusion_named_brands_only"]["across"]))
    assert h["inclusion_named_brands_only"]["brands"] == 100
    A = h["coding"]["answers"]
    ph("mac_o", A["MAC alone, not counted"]["older"], A["MAC alone, not counted"]["older"]), ph("mac_n", A["MAC alone, not counted"]["newest"], A["MAC alone, not counted"]["newest"])
    ph("lor_o", A["L'Oreal alone, not counted"]["older"], A["L'Oreal alone, not counted"]["older"]), ph("lor_n", A["L'Oreal alone, not counted"]["newest"], A["L'Oreal alone, not counted"]["newest"])
    ph("ford", A["Henry Ford counted as Ford"]["newest"], V.count(A["Henry Ford counted as Ford"]["newest"]))
    m = res.mac = h["mac_row_corrected"]
    ph("mac_so", m["older"]["score"], V.rnd(m["older"]["score"], 0)), ph("mac_sn", m["newest"]["score"], V.rnd(m["newest"]["score"], 0))
    ph("other_max", max(h["other_rows_largest_change_in_inclusion"].values()), V.rnd(100 * max(h["other_rows_largest_change_in_inclusion"].values()), 0))
    assert abs(res.ev["hours"] - 3) < .05 and res.prov["n_missing"]["value"] == 0 and res.prov["c_six"]["value"] == res.prov["c_score"]["value"]


def change(text, entries):
    for place, old, new, _ in entries:
        if text.count(old) != 1:
            raise SystemExit(f"after_v0_68: {text.count(old)} times in place of once ({place}): {old[:90]}")
        text = text.replace(old, new)
    return text


def write_list(path):
    L = ["# v0.68: every change of wording made after the result was known", "",
         "The text for every registered outcome was committed at `94eb51c9`, 13:51 UTC on December 23, 2026, before the first request (14:26 UTC). A script picked the versions that fit the verdicts. After that, the passages below changed, in two rounds on the same day: once with the result, and once after an independent check by a separate session of Claude, which is not a person. Where a passage changed twice, the last wording is shown. No verdict and no number of the scorer changed. Names in double braces stand for printed numbers.", ""]
    for name, E in (("Paper", PAPER), ("Report", [REPORT_TITLE] + REPORT[:1] + [REPORT_CARD_1, REPORT_CARD] + REPORT[1:] + [REPORT_TABLE, REPORT_NOTE, REPORT_AI]), ("Site page", SITE)):
        L += [f"## {name}", ""]
        for i, (place, old, new, why) in enumerate(E, 1):
            if old == "# 4. Discussion":
                old, new = "(nothing)", new.replace("\n\n# 4. Discussion", "")
            q = lambda s: "\n".join("> " + x for x in (s or "(taken out)").strip().split("\n"))      # noqa: E731
            L += [f"**{i}. {place}.** Why: {why}.", "", "Before:", "", q(old), "", "After:", "", q(new), ""]
    L += ["## The final report", "", "The author's statement replaced its placeholder, and the report says that the paper is being finished and isn't public yet. December 23, 2026.", ""]
    L += ["## Figures", "", "Three changes to layout and none to data. In Figure 1 of the paper the numbers on the right were moved apart. In Figure 2 a name moves to the left of its dot when another dot is in the way. The note under the report's first chart says that the brands are those with a Consistency score.", ""]
    Path(path).write_text("\n".join(L), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:] != ["--list"]:
        sys.exit(__doc__)
    write_list(HERE / "CHANGES_AFTER_RESULT.md")
    print("written:", len(PAPER), "in the paper,", len(REPORT) + 5, "in the report,", len(SITE), "on the site page")
