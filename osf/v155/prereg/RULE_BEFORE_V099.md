# Twelve writers: how we will use the shoppers' shares of v0.99

**December 26, 2026. This page is made public before v0.99 asks its first question.** At that moment nobody can know the shares it speaks of. "Twelve writers" is a study of ours in preparation (working number v1.55). It will be locked after v0.99's answers exist, and perhaps after its score. That's why the rule stands here first. The full registration will carry the same rule.

**The question.** Twelve AI models write shopping questions, each in its own way. From their questions we work out a brand's share of AI answers and a range. Does that range hold the share that shoppers' own searches give?

**What we take from v0.99.** Its answers to the 48 Amazon searches a category (set `people`), as its public result file has them, read and joined by its own rules. A search counts if all three models answered. A brand's share is, for each search that counts, the part of the three models that name it, and then the mean over the searches. A category is used if v0.99 finds it usable, at least 36 of its 48 searches count, and our own answers there are complete enough (90% from each model).

**What we ask.** The same categories (eight, or six if v0.99 stops at six), the same three models, the same last words. Twelve writers, four each from Anthropic, OpenAI and Google, write 12 questions a category. Their requests are in `requests_v1_55.csv`, beside this page (SHA-256 `436183c98c76f0ccd5a96ff67430dcddd4ad0f6986a9b280329718d2bf368e0c`). Our answers are read by v0.99's program with v0.99's spellings and joins. New names in our answers are joined from a list without counts, and that never changes how v0.99's answers were read.

**The range.** For each brand that our writers' questions bring up in 10% or more of the answers, on average over the writers:

- m and v: the mean and the variance (divisor w − 1) of the brand's share over the w writers that count (at least 8 of 12 questions answered by all models). p = (36m + ½) ÷ 37. v is at least p(1 − p) ÷ 36.
- u: the variance of the brand's share over the n searches that count (divisor n − 1), at least p(1 − p) ÷ 3.
- s = √(v ÷ w + u ÷ n). The second part widens the range for the luck of 48 searches.
- a = 1/72, h = t × s × (1 ÷ (m + a) + 1 ÷ (1 − m + a)), with t the 97.5% point of Student's distribution for w − 1 degrees of freedom. The limits are ln((m + a) ÷ (1 − m + a)) − h and + h, each put back by (1 + 2a) ÷ (1 + e^(−z)) − a and cut at 0 and 1.

The range **holds** the shoppers' share if that share, in whole percent (halves up), lies within the limits in whole percent, borders included.

**The bar.** In each category with at least four such brands: the part of them for which the range holds. Then the mean over the categories, with Student's 95% interval. **HOLDS** if the whole interval is above 0.80, **FALLS SHORT** if it is below 0.80, otherwise **UNDETERMINED**. With fewer than six categories it is UNDETERMINED.

**What a client report prints.** Always the count of answers that name the brand.

| Ending | Besides the count |
|---|---|
| HOLDS, and the printed range is narrow enough (the mean half-width for brands at 30% to 70% is below 20 points, with its whole interval) | The brand's share with its range |
| HOLDS, and the range isn't shown to be that narrow | Groups of brands, no share |
| FALLS SHORT | Groups of brands, no share. We say that shoppers' searches gave other shares than our questions |
| UNDETERMINED, or v0.99 or this study has no usable result | Groups of brands, no share |

The printed range is the same without u, so it is narrower than the tested one. We print beside the result how often that narrower range holds, and how often the tested range holds when the brands of a category exchange their searches.

**What the test can see, on made-up answers (200 studies a row).** The leaning is what shoppers share and none of our requests has.

| Shoppers' leaning, against one more way of asking | Range holds | HOLDS / UNDETERMINED / FALLS SHORT, % |
|---|---|---|
| None | 95% | 100 / 0 / 0 |
| Half | 87% | 56.5 / 43.5 / 0 |
| Three quarters | 78% | 2.5 / 91.5 / 6 |
| As far | 69% | 0 / 24.5 / 75.5 |
| One and a half times | 52% | 0 / 0 / 100 |
| Twice | 42% | 0 / 0 / 100 |

**What we knew.** v0.80's answers in these eight categories are public. A session that worked on them proposed this test and picked 0.80 after a table like the one above. One request ("need") came in after we had read how v0.99 sorts its searches (most name a feature or only the product). The author's yes comes with the lock.

**What may still change:** a writer that its maker doesn't serve gives way to a reserve of the same maker with the same request, and questions that break a rule are replaced. If anything else on this page has to change, the registration says so, and says whether v0.99's shares were known by then.

The statement on conflicts of interest is in v0.99's registration, §8, and will be in this study's. The author takes responsibility for the publication.
