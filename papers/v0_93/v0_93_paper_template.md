# Abstract {-}

Our scores of brands in AI answers follow a fixed list of brands in each category. A brand outside the list is invisible to them, however often an AI names it. This study counts what share of the brand recommendations of three AI models goes to brands on our lists, in 2,970 archived answers in 11 US categories. {{>abstract}} It is a count without a verdict, and a re-analysis of answers that had been used before. A brand's own share of answers does not depend on the list. Its place among brands does.

**Keywords:** AI availability; brand availability; AIAS; pre-registration; Ehrenberg-Bass; brand lists; coverage; consideration set; large language models; brand recommendation

**JEL codes:** M31; L81, L86, D83, C18

# 1. Why we counted

The lists behind our scores were made from sales rankings or by hand, before anybody saw what AI recommends. A brand's Presence is the share of answers to open questions that name it. The questions show no list, and other brands do not enter into it. A brand's place is different, and so is any figure that compares it with the rest of the list. If AI recommends five missing brands more often than the third brand on a list of 24, that brand is eighth.

# 2. What we did

**The answers.** We used 2,970 answers of two studies, v0.75 and v1.28, from December 2026: three AIs, three runs a question, web search off. Another 1,596 answers, from v1.44, stand beside them. All had been read before for other questions.

**What counts as a recommendation.** A program reads the answers by rules. A recommendation is a brand name that opens an entry of the answer: an item of a list, a heading or a row of a table. Names inside a description do not count, and brands under a heading such as "Avoid" are left out. A brand counts once an answer. On other answers, used to tune it, the program found 99% of the listed brands that a search of the whole text finds.

**What a brand is.** Three files, locked with the registration, say which names are on our lists, which belong to other brands and which are no brand at all. One AI session sorted them. A second session of the same model sorted 330 again, and both agree on 99%.

**The figure.** Coverage is the share of all recommendations in a category that goes to brands on our list. Its 95% interval treats the questions as a sample. A category in which more than 2% of the names could not be sorted gets no figure.

**Why there is no verdict.** The first drafts had a bar at 90%. A review before the lock found that a yes was almost out of reach, because the coverage of three lists had been seen on other answers and published counts pointed to misses in others. A verdict that can hardly come out as yes tells a reader nothing, so it was taken out. No category and no list is called good or bad.

**The text.** This paper was written before the count. A program put in the figures and chose the sentences by fixed conditions.

# 3. The count

{{>RESULTS}}

# 4. What it means

{{>discussion}}

**What no figure here can say.** {{>cannot}}

# 5. Limits

1. Coverage depends on how many brands we follow, 16 to 24 a category, and on how many the category has. A low figure in a wide category such as spirits says that the category is wide.
2. Some lists hold only leaders and a sample of the rest.
3. An answer with twelve names weighs twice as much as one with six. The figures by AI show whether that matters.
4. AI models wrote all the questions, and no set of questions is the true one.
5. The model that sorted the names belongs to the same family as one of the three measured. A brand that it does not know can be missed twice.
6. The chains of a hotel group count apart. The column on owners shows what that does. In the other categories owners were not marked, so a missing brand there can belong to a company on our list.
7. The answers come from three AIs in December 2026, in US English, through the developer services with search off. Two Gemini models are mixed.
8. Near 100% the interval holds the truth less often than 95 times in 100, because a share cannot go above 100%.
9. One rule of the program lifts coverage a little: when a short entry holds a listed name and another one, it counts for the listed brand alone.

# 6. One of a group of studies

These are the registration's words.

{{>GROUP}}

# Declarations {-}

{{>DECLARATIONS}}

**Data and code.** The registration, the three files of names, the reader, the scorers and the results are at github.com/thirdsystem-aias/aias, tag `v0.93-prereg-r1`, folder `osf/v93`, and at OSF (osf.io/ec6wh), folder `v93`.

# Appendix. Who is named most, and who is missing {-}

{{>APPENDIX}}
