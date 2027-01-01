## Entry 4 (2026-12-03; ex post, written after publication of the paper and brief; a descriptive corrected and a missing flag recorded; no verdict touched)

**Approval.** Pablo Ulpiano González Castro, January 1, 2027, 00:16 CT: “Ya” (yes), in answer to the question “Once you’ve read both files: do you approve the seven interest notes, and publishing everything on January 1 to OSF, the website and GitHub?”

**Status.** Written after the single scoring run (tag `v0.45-scoring-locked`, commit 2d83c30) and after the paper and brief went public on 3 December 2026. No hypothesis, threshold, seed or verdict rule is touched. `score_v0_45.py` is not edited and `v45_verdicts.json` (SHA-256 0e76b956…) stays as scored. No model or API was called.

**1. Descriptive 5, cited-domain overlap: the scorer departed from the inherited rule.** v0.42's clarification C27 (scorer note N13, function `_cited_domain` in `score_v0_42.py`) says that for Gemini's grounding redirects (host `vertexaisearch.cloud.google.com`) the cited domain is the citation's title when it is a host name, else "unresolved-google-redirect". v0.45 inherits v0.42's descriptives. Its scorer's own `cited_domain_overlap` calls `S._domain(url)` on the raw link instead, so Gemini 4 Argon's list of most-cited domains is the single redirect host at both waves, and the verdict file records a Jaccard overlap of 1.0 for it. The paper prints "Gemini 4 Argon 1.00" (section 3.7).

Recomputed after scoring with `_cited_domain` in place of `_domain` inside the locked `cited_domain_overlap`, on the locked raw files (`t4_raw.jsonl` f3109091…, `t5_raw.jsonl` 457ba68b…): Gemini 4 Argon 0.2121 (7 shared domains of 33; 67 distinct domains at t4 and 68 at t5; no unresolved redirect at either wave; 8 domains tied for the last places of the list at each wave, and the result is 7 of 33 for every way of breaking the tie). Claude Fable 5.2 and GPT-6 Astra are unchanged at 0.4286 under the scorer's ordering; over all ways of breaking their ties at the 20th place the ranges are 0.3793 to 0.4286 and 0.4286 to 0.5385. Run as the scorer ran it, the same script returns the verdict file's lists and values for all three models exactly. Citations come from 16 and 14 of Gemini's 90 search-on answers at t4 and t5 (75 and 78 for Claude Fable 5.2; 86 and 84 for GPT-6 Astra).

Files: `w4_cited_overlap_v45.py` (SHA-256 84359724…) and `w4_cited_overlap_v45_out.json` (SHA-256 d2e91a45…), deposited at `v45/corrections/`. The function bodies in the script are copied from the locked files and named there.

**2. MC_Search flag not carried into the search-on results.** Section 2.7 applies v0.42's MC_Search ("Below 25% flags that model's S1 as "search rarely used" in every S1 result"). The scorer raised the flag for Gemini 4 Argon at t5 (14 of 90 answers with a search; `flag_search_rarely_used: true`). The paper, the brief and the study page state the search-on results without it. The flag is supplied by the correction note of the same date.

**Effect on inference.** None on any verdict: descriptive 5 is not read by any test, and H_Stab_Search_Presence is CONFIRMED as scored. The search-on result should be read with the flag: for Gemini 4 Argon, 76 of 90 search-on answers used no search.

**Before t6.** `cited_domain_overlap` is to be corrected to call `_cited_domain` in the t6 scorer, by a dated change made before any t6 answer exists.
