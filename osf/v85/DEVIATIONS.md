# DEVIATIONS: v0.85 (does your line work on AI?)

Dated entries, oldest first. The registration is `prereg/PRE_REGISTRATION_v0_85.md`.

## Entry 0: conflict of interest (December 25, 2026, before the lock)

The statement of the registration's §8 is the whole of it. No brand of the author's employer or of the group it belongs to is among the brands used. No search for agency or supply ties was made, and none is claimed.

## Entry 1: separate review (December 25, 2026, before the lock)

Done by another session of the same AI model that drafted the study. No model was asked anything. What it did and changed:

1. **Blind scorer.** Written from the registration's text and the layout of the files in `prereg/`, and frozen before any script was opened (SHA-256 `538ea8ccd0426b40b412ccc229ba496322ef42f6032278217284899820205154`). On made-up answers it agreed with the study's scorer on the main label and figure. Seven differences: whether the leader of a category can be a brand outside the list, how places inside a category are scaled, whether "&" cuts a name such as H&M, which full stops cut (not the one in "Carl's Jr."), and whether fame weighs the models the same when answers are missing (five unclear sentences, now clear; for fame the study's scorer was changed); one error in the study's scorer, which gave equal lifts different places when their sums differed in the last digits (now rounded); and one error of the blind scorer itself with a web address in a table. `checks/blind_scorer_v0_85.py` is the version after that.
2. **The ideas.** Read against a rule written down first: an idea names no kind of product, customer, place or company fact that the line doesn't name. 27 of the 158 ideas were reworded, because they leaned on what the brand sells (beef for Wendy's "Always Fresh. Never Frozen.", coffee for Starbucks, treats for Dairy Queen), or pointed to a campaign or a model name. Two lines went out, Arby's and Chrysler's, because nothing is left to ask for. The mark of Auntie Anne's line changed to "can't be checked". The reviewer had seen the brands beside the ideas, so this wasn't a blind reading.
3. **The main test.** An AI that only knows what each brand sells or is known for passes it. The registration now says so in its summary, in §5, and in a fixed sentence after CONFIRMED. The words for FALSIFIED said "hardly more often", which would be wrong for a real gain of six points; they now give the bar. The figure without cars and fast food is printed.
4. **Files.** The public tables listed the lines in the order of people's scores, though without the scores. They're now in the order of the alphabet. Two descriptions of characters weren't on the pages given as their source; both were changed.
5. **An interval.** The error of the partial rank correlation used n - g - 2 and now uses n - g - 3, the usual one.
