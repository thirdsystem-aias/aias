# v0.95 log. Entries are added in order; after the lock none is edited.

## Entry 0 (before the lock, December 25, 2026): what was done with the real figures
- `freeze_v0_95.py` copied naming and order by size from public commits. It prints the number of brands and of brands ever named in each set. It works out no correlation.
- The tests reproduce published totals from the inputs: v0.72 (0.385), v0.73 (0.489) and seven sets of v0.44. No separate set of v0.72 or v0.73 is printed. Naming against the Amazon ranks of v0.26 wasn't worked out.
- No average, interval or range was worked out on real figures. The scorers were run on made-up inputs of the same shape, and the real run was tried once to see that it refuses without the lock. It did.
- The rules were written with the published figures known (registration, section 2). The floor of 4 named brands was set before the counts were printed, with one exception: that only two rum entries are ever named was known from the paper of v0.72.
- Number: no branch, worktree or tag used v0.95 on December 25, 2026.
- Open: a separate review by a session that didn't write this.

## Entry 1 (before the lock, December 25, 2026): the review
A second session of the same AI model reviewed the kit. It wrote no part of the first draft. No pooled figure was worked out on real data, and no separate figure of the spirits or of the companies was printed.
- **The list, blind.** From the rule in section 3 alone it searched 83 study addresses (81 studies), 80 public papers and 249 registration files on public branches, and arrived at the same six studies and the same reason for leaving out v0.29 and v0.71. It had seen the number of studies and four categories in the text's header before. It missed v0.70, which the first list names and leaves out.
- **A scorer, blind.** Written from sections 4 and 5 before any script was opened, and frozen in a local commit at that point (SHA-256 352308938b2acb677903d106f908b19f38c61aab765ec8478e8e87245fb01af9). On 40 made-up records it gave the first scorer's words every time, and figures within 0.0000001. It is kept unchanged as `review/score3_blind_r0_v0_95.py`. It follows the rule of r0, so its words and its range with sets in studies differ from the rule in force.
- **No verdict.** The bar of 0.30 was chosen with most of the figures known, a no couldn't happen, and a yes would have changed nobody's plan (section 5). The bar and the three words are gone. The study is a summary under a rule fixed beforehand.
- **The range for the next category** used 5 degrees of freedom with sets in studies and 19 (two fewer than the sets) with sets alone. Both now lose two: 4 and 19. A made-up check shows that even so the range holds about nine new categories in ten, and the text says that.
- **v0.26.** Naming in place of recognition may raise the average. The text says so. The first draft printed three figures of v0.26 with recognition and called them published. They aren't: they belong to a correction of v0.26 planned for January 2027. They are out of the text and the scripts, and the repeat that needs them runs after that correction is public. The earlier drafts of this kit, which held them, stay out of the public history, so this branch starts with the present text.
- **Code.** A set without rows is refused by name; before, the scorer stopped with a program error. Tests: 10.
