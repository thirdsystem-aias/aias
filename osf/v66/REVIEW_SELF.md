# Review record: v0.66, r3

2026-12-22. An independent session of the same model (Claude Opus 5.6) reviewed r1 and found five blocking points. This file says how each was handled and what the drafter still sees as weak. It replaces the self-review of r1, which is in commit `8e76fb45`.

## The review's points on this study

| Point | Handling |
|---|---|
| B1. The matching study depends on paid coders | Moved to its own registration |
| B2. The seed can be chosen by whoever makes the commit | Public random value drawn 600 seconds or more after the deposit (§4). In this study it sets only the question order and the recheck list |
| B3. Non-breaking hyphens in the matchers | Belongs to the matching study; not relevant to yes/no answers |
| B4. The $60 stop isn't in the code | Pause $40, hard stop $60, in the code, text and tests, with the whole collection run through the batch path |
| B5. A pass is described too broadly | §6 uses the reviewer's wording and lists what a pass doesn't show |
| S1. All names are coined | 240 names, half plausible; both rates printed if they differ by 0.10 or more |
| S2. Obscure arm | 100 brands, closed question, reading fixed in §2.3 |
| S3, S4. The open question and its judge | Dropped, with the gap stated in §7 item 5 |
| S7. Unreported labor | §3.3 and §8 say who ran the screen; the log is deposited |
| S8. The recheck could be lost | The scorer refuses to run without it, and a script draws the blind list |
| S9. The anchor check can't fail where it matters | The "no" brands of t₅ are reported beside it |
| S10. Window | Opens at the lock |
| Nit 4. A test that would fail after the lock | Removed; the suite is the same before and after |

## Still weak

1. **The screen reads titles and addresses only**, and it missed one real firm in a group of three. Plausible names are the likelier to be in use.
2. **97 names were rejected on sight.** That is judgment, made before any model was asked, and it may have removed some names that sounded most like real brands.
3. **Obscurity is a judgment**, and the four lists differ in kind. A few drawn names (for example "On-Stage" or "Direct Sound") are better known for other products.
4. **Two of the four lists carry no date** other than the day they were read.
5. **The Carbon cost ratio comes from 12 longer calls.** Short yes/no answers may behave differently. The limits cover it.

## The second review (of r2)

Another independent session of the same model. All its blocking points were applied: the anchor file now names the tag object; its check of 60 names replaced the one planned for the pre-registrant; two obscure brands were replaced; the open bracket in §8 was closed. So were its other points: locked files are compared with the tag at every step, 280 names, unclear answers also counted as yes, and Google's page.

## What was run

22 tests pass with the network blocked. Parity: 264 archived answers, 0 differences. Dry run: 1,404 calls, nothing sent. The lock sequence was rehearsed in a throwaway clone with invented answers. Web calls for the whole draft: about 206, all search or page reads; no sign-in, no model call, no spend.
