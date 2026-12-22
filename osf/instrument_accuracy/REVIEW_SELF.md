# Self-review of the instrument-accuracy pre-registration

2026-12-22. The drafter attacked its own design. This doesn't replace an independent review, which should come before the lock.

## Found and fixed

| # | Attack | Fix |
|---|---|---|
| 1 | The brief asked for t₅'s panel, but Gemini 4 Argon was retired on December 15 and its requests go to Gemini 4 Carbon. A three-model verdict would have mixed in a model that produced none of the t₄ or t₅ figures. | Fable and GPT-6 Astra decide; Carbon is reported apart; the text says Argon's rate can't be measured any more (§3.4). |
| 2 | With a seed written in a public script and an archived frame, anyone could work out the Part B sample before the lock, and the bars could be tuned to it. | The draw is seeded by the lock commit's SHA, and the first tag keeps that role if the text is amended (§4.3). |
| 3 | A tired reader who misses a brand in a long answer makes the software look wrong. | A second person decides every difference, mixed with decoys and without knowing who marked what. The unadjudicated figures are printed too. |
| 4 | Settling only the differences can only bring the reader and the machine closer. | The decoys and the 30-answer overlap estimate errors that both share (MC_Decoys, MC_Coder). |
| 5 | With zero errors, a bootstrap gives an interval of width zero. | Clopper-Pearson on an effective sample size, with a design-effect floor of 1.5 (§5.3). |
| 6 | "Named" could be defined so that the software passes: count only the registry's exact form. | The primary recall counts every form a reader would accept. The narrow one is printed beside it, and the risk that the primary fails is stated in §1. |
| 7 | The sheet claimed to hide the model, but OpenAI's citation links carry `utm_source=openai`. | The tag is removed from the displayed text (with a test), and §4.4 admits that links show search was on. |
| 8 | A high false-alarm rate could be read as "the models don't know most of the brands". | §5.2 gives the arithmetic: at a yes-rate of 0.97 the corrected share is still 0.94 with false alarms at 0.50. What fails is the inference about single brands. |
| 9 | An invented name may turn out to be real, and dropping only the names that drew a yes would lower the rate by selection. | The re-check mixes yes and no names and is blind; the registered result keeps every name (§5.4). |
| 10 | The model may have drifted since t₅. | The 88 closed registry names are asked again in the same run (MC_Anchor). |
| 11 | A blank row in a coding sheet could mean "no brands" or "not read". | Export is blocked until each item is marked done, and the scorer refuses incomplete files. |
| 12 | "No" to an obscure real brand may be correct, because the question says "commonly recognized". | That arm has no bar (§3.2). |

## Open, and not fixable by the drafter

1. **The web screen and the obscure list need the web.** Several candidates look like words or surnames that may be in use (for example "Vinano" and "Danera"). Two candidates per name should cover that, but nobody has checked.
2. **Recall may well fail.** The matchers look for full registry names in four categories. If answers often say "Dior" or "Milani", recall falls below 0.95. That would be a true finding about the published figures, and §6 says what follows.
3. **The middle ground is wide.** True false-alarm rates of about 0.05 to 0.15 and matching errors of about 0.03 to 0.07 will usually end UNDETERMINED. Halving that band would take roughly four times the names and coding hours.
4. **Precision assumes about 5.6 named brands per answer.** With fewer, the intervals widen.
5. **The bars are judgments.** The reasons are in §2; no outside standard fixes them.
6. **The open question's power is low** (0.68 at a true rate of 0.02 for both models), and it takes over 90% of the money. Dropping the obscure and registry arms there would save about $12 and lose the real names the judge check needs.
7. **The declaration in §9 has two dashes** that the voice checker flags. They are part of the locked wording and were left alone.
8. **Coders are trained by the program.** Independent here means that they had no part in building the instrument and don't see its codes.

## What was run

24 synthetic tests pass, with every network connection blocked. The coding page's logic was run outside a browser with a stub and works for both sheet types; nobody has opened it in a real browser. The coder in this branch reproduces t₅'s locked tables (12,360 cells, 0 differences; the 72 open answers weren't re-judged). The dry run prints 1,092 calls and sends nothing. `--collect`, the sampler and the scorer all refuse today. One test checks that refusal and will need its expectation changed once the final probe file exists.
