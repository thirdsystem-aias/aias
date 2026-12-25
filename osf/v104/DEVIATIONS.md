# v1.04 log. Entries are added in order; after the lock none is edited.

## Entry 0 (before the lock, December 25, 2026): conflicts, and what was looked at

**Conflict of interest.** The general statement of December 24, 2026 stands in section 11 of the registration. v0.80 counts every brand that an answer names, so nobody can say today which brands this study will hold. Its list of ties (`osf/v80/prereg/ties_v0_80.csv`) marks brands that will probably be named, so the statement says "some of those brands are in this study". No brand was left out or chosen for that reason, and no rule here treats a marked brand differently. No new search for ties was made. The three makers of the models are tied to the group as section 11 says.

**Older answers.** v0.93's published codes of v0.75 and v1.28, and v1.29's public answers, read with v0.93's public reader: five categories, the three AIs of v0.80. They had been read before for other questions, and earlier the same day for the idea of this study: 65% of the three names stay among the first five with another kind of question, and 73% are the category's most named brands. No verdict was worked out from them.

**What they were used for.** The forecast of the registration's section 2, and these choices:

| Choice | What was compared | Taken |
|---|---|---|
| Length of the lists | Three and five names | Three. That is what a page would print. Five names is printed beside it |
| Main figure | Swaps won, against one half and against 55%; points between the two names, against 0, 3 and 5 | Points against 0. On made-up AIs it settles more often, both ways, than swaps won against one half. On the older answers a bar of 5 points gave CAN'T TELL in 73% of the draws |
| Cases a category needs | 3, 5 and 10 | 3. With 10, up to half of the categories left when answers followed fame closely |

The first forecast, with lists of three, was made by a trial script that used one AI's answer a question in part of the sets by mistake. It said yes 64%, can't tell 36% and no 0% for the figure taken here. The script in `review/` replaced it and says 52%, 47% and 1%. Both the choice of the figure and that of the bar were made with the first one.

**v0.80.** Its registration, scripts and log were read. No answer of it existed, and no lane of this program had opened one.

**Made-up answers.** The two scorers, the tests and the power table use nothing else.

**The group.** The register's second version, v0.80's Entry 8 and the other registrations say twelve studies. This is the thirteenth and was added after them. They aren't changed.

## Entry 1 (before the lock, December 25, 2026): the review by a separate session

Another session of Claude (Opus 5.6) read the registration and the scripts. It had written none of them. It used made-up answers and the older public ones, and opened no answer of v0.80, because none existed.

**A third scorer.** It was written from the registration's text alone and frozen in a commit before the scripts were opened (`review/blind_v1_04.py`, commit bfd117a1, SHA-256 `26de6751b24c9833a6db3d1bfbc1760b7ca3b1f00e7c56d39675d76cab346073`). `review/compare_v1_04.py` sets it against the study's two scorers on 84 made-up studies of 10 categories: five names an answer, with holes, refusals, level names, short answers, and one AI that refuses most of the time. The word, the main figure, its interval and the figures by category were the same from the first run. Two figures that are only printed beside it weren't, because the text left something open, and the third scorer crashed where a list is empty. The text now says it, and two places of the third scorer were changed to match and are marked. Then all three agreed in all 84.

**What changed in the text and the scripts:**

| Found | Change |
|---|---|
| Very strong habits of each AI give a yes in 100 of 100 made-up studies. The first table stopped at weaker habits (4 of 100). The text asked for a remark if the lead goes away against each AI's own leaders, and didn't say when that is | A fixed rule: a yes without a clear lead over that second rival is marked "only a matter of which AI", with its own row of consequences. Both scorers work it out. In 100 more made-up studies a line, the mark stood on every yes that came from habits alone (1, 77, 100 and 100 yeses, from strong to extreme habits) |
| The forecast hangs on car insurance, and the text said so in half a sentence | The forecast is given again without each category. Without car insurance the own list is 1.4 points ahead instead of 6.8, and a yes comes in 25% of the draws instead of 52% |
| Nothing would have shown whether the result hangs on one category too | Printed beside it: in how many categories the own list is ahead, and which category would change the word if it were left out |
| An answer without brand A has a free place, so the others rise by arithmetic. Does that help A's own list? | It doesn't. Both names of a swap are looked at in the same answers. With fame and luck alone, the own list loses by 5.9 points with five places an answer and by 5.3 without places (`review/free_place_v1_04.py`). The text explains it |
| If fewer than three other brands were named, the scripts filled a list with names that no answer behind it held | Such a list is shorter now. With five names an answer this hardly ever happens |
| Not said: that an answer without a brand counts, how level names are handled against the second rival, and over which brands the shares are taken | Said |
| "Instead of you" can be heard as "took your place" | Section 1 says what it means: named in an answer that doesn't name you |

The power table was run again with the changed scripts and two more lines. The rule for the three words, the bar and the length of the lists are as they were.

**Kept, after a doubt.** The word is a yes in 45 of 100 studies when the own list is really 3.6 points better. So a small gain will probably end as CAN'T TELL. A plain count without a word was considered. The rule stays, because both other words can come out in made-up cases that are plausible, and a count would leave every reader to decide alone whether a few points mean anything.
